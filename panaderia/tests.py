import os
from unittest import mock

from django.test import SimpleTestCase

from .mongo import mongo_mode
from .views import cantidad_entera_positiva, numero_valido


class NumeroValidoTests(SimpleTestCase):
    def test_acepta_numeros_y_cadenas_numericas(self):
        self.assertEqual(numero_valido('2.5', 'precio'), 2.5)
        self.assertEqual(numero_valido(3, 'precio'), 3.0)
        self.assertEqual(numero_valido('0', 'precio'), 0.0)

    def test_rechaza_texto_y_vacios(self):
        for valor in ('abc', '', None):
            with self.assertRaises(ValueError):
                numero_valido(valor, 'precio')

    def test_rechaza_valores_no_finitos(self):
        for valor in ('nan', 'inf', '-inf'):
            with self.assertRaises(ValueError):
                numero_valido(valor, 'precio')

    def test_el_mensaje_incluye_el_nombre_del_campo(self):
        with self.assertRaises(ValueError) as ctx:
            numero_valido('x', 'costo unitario')
        self.assertIn('costo unitario', str(ctx.exception))


class CantidadEnteraPositivaTests(SimpleTestCase):
    def test_acepta_enteros_positivos(self):
        self.assertEqual(cantidad_entera_positiva('10'), 10)
        self.assertEqual(cantidad_entera_positiva(1), 1)

    def test_rechaza_cero_y_negativos(self):
        for valor in ('0', '-5', 0, -1):
            with self.assertRaises(ValueError):
                cantidad_entera_positiva(valor)

    def test_rechaza_decimales_y_texto(self):
        for valor in ('2.5', 'diez', '', None):
            with self.assertRaises(ValueError):
                cantidad_entera_positiva(valor)


class MongoModeTests(SimpleTestCase):
    def test_por_defecto_es_local(self):
        with mock.patch.dict(os.environ, {}, clear=False):
            os.environ.pop('MONGODB_MODE', None)
            self.assertEqual(mongo_mode(), 'local')

    def test_acepta_atlas_sin_importar_mayusculas(self):
        with mock.patch.dict(os.environ, {'MONGODB_MODE': ' Atlas '}):
            self.assertEqual(mongo_mode(), 'atlas')

    def test_rechaza_modos_desconocidos(self):
        with mock.patch.dict(os.environ, {'MONGODB_MODE': 'nube'}):
            with self.assertRaises(RuntimeError):
                mongo_mode()

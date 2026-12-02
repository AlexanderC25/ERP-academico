import os
from functools import lru_cache
from pymongo import MongoClient
from pymongo.errors import PyMongoError

def mongo_mode():
    mode = os.getenv('MONGODB_MODE', 'local').strip().lower()
    if mode not in ('local', 'atlas'):
        raise RuntimeError('MONGODB_MODE debe ser local o atlas')
    return mode

@lru_cache(maxsize=1)
def get_database():
    mode = mongo_mode()
    uri = 'mongodb://127.0.0.1:27017' if mode == 'local' else os.getenv('MONGODB_URI', '')
    if not uri:
        raise RuntimeError('Configura MONGODB_URI en .env para Atlas')
    client = MongoClient(uri, serverSelectionTimeoutMS=5000)
    try:
        client.admin.command('ping')
    except PyMongoError:
        client.close()
        raise
    return client[os.getenv('MONGODB_DATABASE', 'panapp')]

def mongo_status():
    try:
        get_database().command('ping')
        return True, 'Conectado a MongoDB ' + mongo_mode()
    except (PyMongoError, RuntimeError):
        return False, 'No se pudo conectar a MongoDB. Revisa el servicio local o la configuracion de Atlas.'

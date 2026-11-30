import os
from functools import lru_cache
from pymongo import MongoClient
from pymongo.errors import PyMongoError

@lru_cache(maxsize=1)
def get_database():
    uri = os.getenv('MONGODB_URI', '')
    if not uri:
        raise RuntimeError('Falta configurar MONGODB_URI en .env')
    client = MongoClient(uri, serverSelectionTimeoutMS=5000)
    client.admin.command('ping')
    return client[os.getenv('MONGODB_DATABASE', 'panapp')]

def mongo_status():
    try:
        get_database().command('ping')
        return True, 'Conectado a MongoDB Atlas'
    except (PyMongoError, RuntimeError) as exc:
        return False, str(exc)

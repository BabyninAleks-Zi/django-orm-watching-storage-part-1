import os
from dotenv import load_dotenv
load_dotenv()


engine_db = os.getenv('ENGINE_DB')

host_db = os.getenv('HOST_DB')

port_db = os.getenv('PORT_DB')

name_db = os.getenv('NAME_DB')

user_db = os.getenv('USER_DB')

password_db = os.getenv('PASSWORD_DB')

secret_key_db = os.getenv('SECRET_KEY_DB')

SECRET_KEY = secret_key_db

DATABASES = {
    'default': {
        'ENGINE': engine_db,
        'HOST': host_db,
        'PORT': port_db,
        'NAME': name_db,
        'USER': user_db,
        'PASSWORD': password_db,
    }
}

INSTALLED_APPS = ['datacenter']

TIME_ZONE = 'Europe/Moscow'

USE_TZ = True

import os
from dotenv import load_dotenv

basedir = os.path.abspath(os.path.dirname(__file__))

load_dotenv(".env")

if os.getenv("SECRET_KEY"):
    print("Load done")
else:
    print(".env loadin failed")



class Config():
    DEBUG = False
    SQLALCHEMY_TRACK_MODIFICATIONS = False


class LocalDevelopmentConfig(Config):

    SQLALCHEMY_DATABASE_URI = "sqlite:///database.sqlite3"
    DEBUG = True

    # That key which encryptes the credentials of user and saves into browser session/cookies
    SECRET_KEY = os.getenv('SECRET_KEY')

    #Type of encryption
    SECURITY_PASSWORD_HASH = "bcrypt"

    # Key which is used to encrypt the password while saving it into locale database
    SECURITY_PASSWORD_SALT = os.getenv('SECURITY_PASSWORD_SALT')

    # Authentication related to - "that request is coming from the actual frontend server only."
    WTF_CSRF_ENABLED = False

    SECURITY_TOKEN_AUTHENTICATION_HEADER = 'Authentication-Token'
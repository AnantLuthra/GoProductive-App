from flask import Flask, jsonify
from application.config import LocalDevelopmentConfig
from flask_cors import CORS
from application.models import db, User, Role
from flask_security import Security, SQLAlchemyUserDatastore, hash_password
from datetime import datetime
import flask_excel as excel

app = None

def create_app():
    app = Flask(__name__, static_folder='frontend', template_folder='frontend', static_url_path='/static')
    app.config.from_object(LocalDevelopmentConfig)
    db.init_app(app)
    
    
    datastore = SQLAlchemyUserDatastore(db, User, Role)
    app.security = Security(app, datastore = datastore, register_blueprint = False)
    CORS(app)
    app.app_context().push()

    from application.resources import api
    api.init_app(app)

    return app

app = create_app()

with app.app_context():
    db.create_all()

    app.security.datastore.find_or_create_role(name = "admin", description = "This is super user")
    app.security.datastore.find_or_create_role(name = "student", description = "This is student")

    db.session.commit()

    if not app.security.datastore.find_user(email = "anant@admin.com"):
        dob = datetime.strptime("2002-12-21", "%Y-%m-%d").date()
        app.security.datastore.create_user(email = "anant@admin.com", password = hash_password("good123"), roles = ['admin'], fullname = "Anant Luthra", dob = dob, qualification = "B.Tech")
    
    if not app.security.datastore.find_user(email = "user1@gmail.com"):
        dob = datetime.strptime("2006-08-22", "%Y-%m-%d").date()
        app.security.datastore.create_user(email = "user1@gmail.com", password = hash_password("good123"), roles = ['student'], fullname = "Rudra Bisht", dob = dob, qualification = "9th class")
    
    
    db.session.commit()

import application.routes

excel.init_excel(app)

if __name__ == '__main__':
    try:
        app.run()
    except Exception as e:
        print(e)

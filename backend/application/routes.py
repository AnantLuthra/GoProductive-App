from flask import current_app as app, jsonify, request, send_file
from flask_security import auth_required, verify_password, hash_password
from application.models import db
from datetime import datetime
from celery.result import AsyncResult

datastore = app.security.datastore



@app.get('/')
def home():

    return '''<div>
        Backend Server Status: Running, click <a href="http://localhost:3000">here</a> to access frontend.
    </div>'''

@app.get("/protected")
@auth_required('token')
def protected():
    return '<h1>Secured this is, actually</h1>'


@app.route("/login", methods=['POST'])
def login():

    data = request.get_json()

    email = data.get('email')
    password = data.get('password')

    if not email or not password:
        return jsonify(
            {
                "message": "invalid inputs"
            }
        ),404
    
    user = datastore.find_user(email = email)
    if not user:
        return jsonify(
            {
                "message": "invalid email"
            }
        ),404
    
    if verify_password(password, user.password):
        return jsonify({
            'token': user.get_auth_token(),
            'role': user.roles[0].name,
        }), 200
    
    
    return jsonify({
        'message': 'password wrong'
    }), 404



@app.route('/register', methods=['POST'])
def register():

    data = request.get_json()

    email = data.get('email')
    password = data.get('password')
    fullname = data.get('fullname')
    str_dob = data.get('dob')
    qualification = data.get('qualification')
    
    if not email or not password:
        return jsonify(
            {
                "message": "invalid inputs"
            }
        ), 404
    
    user = datastore.find_user(email = email)
    if user:
        return jsonify(
            {
                "message": "user already exists"
            }
        ), 404
    
    try:
        dob = datetime.strptime(str_dob, '%Y-%m-%d').date()
    except ValueError:
        return jsonify({"message": "Invalid date format"}), 400


    try:
        datastore.create_user(email = email, password = hash_password(password), roles = ['student'], fullname = fullname, dob = dob, qualification = qualification, active = True)

        db.session.commit()
        return jsonify(
            {
                "message": "User Created"
            }
        ), 200

    except Exception as E:
        print(E)
        db.session.rollback()
        return jsonify(
            {
                "message": "Error Creating User"
            }
        ), 400


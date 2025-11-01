from flask import Blueprint, request, jsonify
from werkzeug.security import generate_password_hash, check_password_hash
from flask_jwt_extended import create_access_token, jwt_required, get_jwt_identity
from models import db, Lecteur

auth_bp = Blueprint('auth', __name__)

@auth_bp.route('/register', methods=['POST'])
def register():
    data = request.get_json()
    hashed_password = generate_password_hash(data['password'], method='bcrypt')
    new_user = Lecteur(nom=data['nom'], prenom=data['prenom'], email=data['email'], password=hashed_password)
    db.session.add(new_user)
    db.session.commit()
    return jsonify({"message": "Lecteur enregistré avec succès."}), 201

@auth_bp.route('/login', methods=['POST'])
def login():
    data = request.get_json()
    user = Lecteur.query.filter_by(email=data['email']).first()
    if not user or not check_password_hash(user.password, data['password']):
        return jsonify({"message": "Login ou mot de passe incorrect."}), 401

    access_token = create_access_token(identity=user.id)
    return jsonify({"access_token": access_token}), 200

from flask import Blueprint, request, jsonify
from models import db, Livre
from flask_jwt_extended import jwt_required

livre_bp = Blueprint('livre', __name__)

@livre_bp.route('/livres', methods=['POST'])
@jwt_required()
def create_livre():
    data = request.get_json()
    new_book = Livre(titre=data['titre'], auteur=data['auteur'], isbn=data['isbn'])
    db.session.add(new_book)
    db.session.commit()
    return jsonify({"message": "Livre ajouté avec succès."}), 201

@livre_bp.route('/livres', methods=['GET'])
def get_livres():
    livres = Livre.query.all()
    return jsonify([{"id": livre.id, "titre": livre.titre, "auteur": livre.auteur, "isbn": livre.isbn} for livre in livres]), 200

@livre_bp.route('/livres/<int:livre_id>', methods=['GET'])
def get_livre(livre_id):
    livre = Livre.query.get_or_404(livre_id)
    return jsonify({"id": livre.id, "titre": livre.titre, "auteur": livre.auteur, "isbn": livre.isbn}), 200

@livre_bp.route('/livres/<int:livre_id>', methods=['PUT'])
@jwt_required()
def update_livre(livre_id):
    livre = Livre.query.get_or_404(livre_id)
    data = request.get_json()
    livre.titre = data.get('titre', livre.titre)
    livre.auteur = data.get('auteur', livre.auteur)
    livre.isbn = data.get('isbn', livre.isbn)
    db.session.commit()
    return jsonify({"message": "Livre mis à jour avec succès."}), 200

@livre_bp.route('/livres/<int:livre_id>', methods=['DELETE'])
@jwt_required()
def delete_livre(livre_id):
    livre = Livre.query.get_or_404(livre_id)
    db.session.delete(livre)
    db.session.commit()
    return jsonify({"message": "Livre supprimé avec succès."}), 200

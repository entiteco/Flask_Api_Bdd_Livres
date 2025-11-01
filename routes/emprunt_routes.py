@app.route('/emprunter/<int:livre_id>', methods=['POST'])
@jwt_required()
def emprunter_livre(livre_id):
    current_user_id = get_jwt_identity()
    livre = Livre.query.get_or_404(livre_id)
    
    # Vérifier si le livre est déjà emprunté
    if Emprunt.query.filter_by(livre_id=livre.id, date_retour=None).first():
        return jsonify({"message": "Le livre est déjà emprunté."}), 400
    
    new_emprunt = Emprunt(lecteur_id=current_user_id, livre_id=livre_id)
    db.session.add(new_emprunt)
    db.session.commit()
    return jsonify({"message": "Livre emprunté avec succès."}), 201

@app.route('/retourner/<int:emprunt_id>', methods=['POST'])
@jwt_required()
def retourner_livre(emprunt_id):
    emprunt = Emprunt.query.get_or_404(emprunt_id)
    if emprunt.lecteur_id != get_jwt_identity():
        return jsonify({"message": "Vous n'êtes pas autorisé à retourner ce livre."}), 403

    emprunt.date_retour = datetime.utcnow()
    db.session.commit()
    return jsonify({"message": "Livre retourné avec succès."}), 200

@app.route('/emprunts', methods=['GET'])
@jwt_required()
def get_emprunts():
    current_user_id = get_jwt_identity()
    emprunts = Emprunt.query.filter_by(lecteur_id=current_user_id).all()
    return emprunts_schema.jsonify(emprunts), 200

from flask_marshmallow import Marshmallow

ma = Marshmallow(app)

class LivreSchema(ma.SQLAlchemyAutoSchema):
    class Meta:
        model = Livre

class LecteurSchema(ma.SQLAlchemyAutoSchema):
    class Meta:
        model = Lecteur

class EmpruntSchema(ma.SQLAlchemyAutoSchema):
    class Meta:
        model = Emprunt

livre_schema = LivreSchema()
livres_schema = LivreSchema(many=True)
lecteur_schema = LecteurSchema()
emprunt_schema = EmpruntSchema()
emprunts_schema = EmpruntSchema(many=True)
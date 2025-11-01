from flask import Flask
#from config import Config  # Import correct du module config
#from models import db, ma
from flask_jwt_extended import JWTManager

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    # Initialisation des extensions
    db.init_app(app)
    ma.init_app(app)
    jwt = JWTManager(app)

    # Enregistrement des Blueprints (routes)
    from routes.auth_routes import auth_bp
    from routes.livre_routes import livre_bp
    from routes.emprunt_routes import emprunt_bp

    app.register_blueprint(auth_bp)
    app.register_blueprint(livre_bp)
    app.register_blueprint(emprunt_bp)

    return app

# Pour exécuter directement l'application si ce fichier est appelé
if __name__ == "__main__":
    app = create_app()
    app.run(debug=True)

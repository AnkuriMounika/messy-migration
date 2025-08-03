from flask import Flask
from flask_cors import CORS
from .routes import main  # Import Blueprint

def create_app():
    app = Flask(__name__)
    CORS(app)

    # Register Blueprint
    app.register_blueprint(main)

    return app

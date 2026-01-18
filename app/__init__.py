import os
from flask import Flask
from .views import bp as views_bp
from .models import init_db, DATABASE_DEFAULT_PATH


def create_app(test_config=None):
    app = Flask(__name__, template_folder=os.path.join(os.path.dirname(__file__), 'templates'))

    # Configuration
    app.config.from_mapping(
        SECRET_KEY=os.environ.get('SECRET_KEY', 'dev-secret-key'),
        DATABASE=os.environ.get('DATABASE', DATABASE_DEFAULT_PATH),
        ADMIN_PASSWORD=os.environ.get('ADMIN_PASSWORD', 'admin'),
    )

    if test_config:
        app.config.update(test_config)

    # Ensure instance folder exists
    os.makedirs(os.path.dirname(app.config['DATABASE']), exist_ok=True) if os.path.dirname(app.config['DATABASE']) else None

    # Initialize DB if needed
    init_db(app.config['DATABASE'])

    # Register blueprints
    app.register_blueprint(views_bp)

    return app


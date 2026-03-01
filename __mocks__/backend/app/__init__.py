from flask import Flask, send_from_directory
import os
from flask_cors import CORS  # Import CORS


def create_app():
    """Create and configure an instance of the Flask application."""
    app = Flask(__name__, instance_relative_config=True)

    # --- NEW: Enable CORS ---
    # This will allow requests from any origin to the /api/ blueprint.
    CORS(app, resources={r"/api/*": {"origins": "*"}})
    # ------------------------

    # --- Database Configuration ---
    app.config.from_mapping(
        SQLALCHEMY_DATABASE_URI='sqlite:///' +
        os.path.join(app.instance_path, 'app.db'),
        SQLALCHEMY_TRACK_MODIFICATIONS=False,
    )

    try:
        os.makedirs(app.instance_path)
    except OSError:
        pass

    # Initialize extensions
    from .models import db
    db.init_app(app)

    # Import and register the blueprint
    from . import routes
    app.register_blueprint(routes.api_blueprint)

    # Serve frontend static files
    frontend_path = os.path.join(os.path.dirname(
        os.path.dirname(os.path.dirname(__file__))), 'frontend')

    @app.route('/index.html')
    def serve_index():
        return send_from_directory(frontend_path, 'index.html')

    @app.route('/')
    def root():
        return send_from_directory(frontend_path, 'index.html')

    @app.route('/favicon.ico')
    def serve_favicon():
        # Return empty 204 No Content to silence favicon errors
        from flask import Response
        return Response(status=204)

    @app.route('/<path:filename>')
    def serve_static(filename):
        return send_from_directory(frontend_path, filename)

    return app

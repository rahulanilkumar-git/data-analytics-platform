from flask import Flask, jsonify
from flask_cors import CORS
from flask_migrate import Migrate
from flask_sqlalchemy import SQLAlchemy

from app.config import Config


db = SQLAlchemy()
migrate = Migrate()


def create_app(config_class=Config):
    app = Flask(__name__)
    app.config.from_object(config_class)
    app.url_map.strict_slashes = False

    CORS(app)
    db.init_app(app)
    migrate.init_app(app, db)

    from app.routes.analytics import analytics_bp
    from app.routes.azure import azure_bp
    from app.routes.data import data_bp
    from app.routes.docs import docs_bp
    from app.routes.health import health_bp
    from app.routes.powerbi import powerbi_bp
    from app.routes.tasks import tasks_bp

    app.register_blueprint(health_bp)
    app.register_blueprint(docs_bp)
    app.register_blueprint(data_bp, url_prefix="/api/data")
    app.register_blueprint(analytics_bp, url_prefix="/api/analytics")
    app.register_blueprint(azure_bp, url_prefix="/api/azure")
    app.register_blueprint(powerbi_bp, url_prefix="/api/powerbi")
    app.register_blueprint(tasks_bp, url_prefix="/api/tasks")

    @app.errorhandler(404)
    def not_found(_error):
        return jsonify({"error": "Resource not found"}), 404

    @app.errorhandler(500)
    def server_error(_error):
        return jsonify({"error": "Internal server error"}), 500

    @app.cli.command("init-db")
    def init_db():
        db.create_all()
        print("Database initialized.")

    return app

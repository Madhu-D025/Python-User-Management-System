from flask import Flask
from app.api.routes.auth import auth_bp
from app.api.routes.user import user_bp
from app.exceptions.handlers import register_error_handlers
from app.middleware.logging import log_request_info, log_response_info
from app.core.config import settings

def create_app():
    app = Flask(__name__)
    app.config.from_object(settings)

    # Middleware
    app.before_request(log_request_info)
    app.after_request(log_response_info)

    # Register Blueprints
    app.register_blueprint(auth_bp)
    app.register_blueprint(user_bp)

    # Error Handlers
    register_error_handlers(app)

    return app

app = create_app()

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

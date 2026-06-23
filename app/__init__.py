from flask import Flask


def create_app():
    app = Flask(__name__)
    app.secret_key = "super_secret_key_12345"

    with app.app_context():
        from app.routes import register_routes
        register_routes(app)

    return app

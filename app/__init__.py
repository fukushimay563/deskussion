from flask import Flask


def create_app():
    app = Flask(__name__)

    from app.routes import main
    from app.routes_api import api

    app.register_blueprint(main)
    app.register_blueprint(api)

    return app

from flask import Flask
from extensions import db
from tasks.routes import my_blueprint_bp

def create_app():
    app = Flask(__name__)
    app.config["SQLALCHEMY_DATABASE_URI"] = "mysql+mysqlconnector://root@localhost:3306/to_do_list"
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

    # initialize extensions
    db.init_app(app)

    # register blueprints
    app.register_blueprint(my_blueprint_bp)

    # create tables (for dev only; use migrations in production)
    with app.app_context():
        db.create_all()

    return app

if __name__ == "__main__":
    create_app().run(debug=True)

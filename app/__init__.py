from flask import Flask
from config import Config
from extensions import db, migrate 
    
def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)    

    db.init_app(app=app)
    migrate.init_app(app=app, db=db)
    
    from app.models import Order, Category    

    with app.app_context():
        db.create_all()

    from app.routes import main
    app.register_blueprint(main)
    
    return app
from flask import Flask
from config import mysql
from routes.user_routes import user_bp

app = Flask(__name__)

# Load DB Configs
app.config.from_pyfile('config.py')
mysql.init_app(app)

# Register Blueprints
app.register_blueprint(user_bp)

if __name__ == '__main__':
    app.run(debug=True)


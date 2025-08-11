from flask import Flask
from flask_cors import CORS
from config import mysql
from routes.user_routes import user_bp
from flasgger import Swagger

app = Flask(__name__)

# Enable CORS for all routes and origins
CORS(app, resources={
    r"/*": {
        "origins": "*",
        "methods": ["GET", "POST", "PUT", "DELETE", "OPTIONS"],
        "allow_headers": ["Content-Type", "Authorization"]
    }
})

# Load DB Configs
app.config.from_pyfile('config.py')
mysql.init_app(app)

# Initialize Swagger
swagger_config = {
    "headers": [],
    "specs": [
        {
            "endpoint": 'apispec_1',
            "route": '/apispec_1.json',
            "rule_filter": lambda rule: True,
            "model_filter": lambda tag: True,
        }
    ],
    "static_url_path": "/flasgger_static",
    "swagger_ui": True,
    "specs_route": "/apidocs/"
}

swagger_template = {
    "swagger": "2.0",
    "info": {
        "title": "User Management API",
        "description": "A simple User Management API with CRUD operations",
        "version": "1.0.0"
    },
    "host": "localhost:5000",
    "basePath": "/",
    "schemes": ["http"],
}

swagger = Swagger(app, config=swagger_config, template=swagger_template)

# Register Blueprints
app.register_blueprint(user_bp)

# Add a root route for testing
@app.route('/')
def home():
    return {
        'message': 'User Management API is running!',
        'endpoints': {
            'health': '/health',
            'users': '/users',
            'swagger_docs': '/apidocs/',
            'api_spec': '/apispec_1.json'
        },
        'status': 'active'
    }

if __name__ == '__main__':
    print("🚀 Starting Flask User Management Server...")
    print("📍 Server: http://localhost:5000")
    print("🏥 Health Check: http://localhost:5000/health")
    print("👥 Users API: http://localhost:5000/users")
    print("📚 API Docs: http://localhost:5000/apidocs/")
    print("=" * 50)
    
    app.run(debug=True, host='0.0.0.0', port=5000)
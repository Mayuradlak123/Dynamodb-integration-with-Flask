from flask import Flask
from api.routes.user_routes import user_bp
from config.db import create_table_if_not_exists
import os
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)

# Register Blueprint
app.register_blueprint(user_bp)

# Initialize DB table
with app.app_context():
    create_table_if_not_exists()

if __name__ == '__main__':
    app.run(debug=os.getenv('FLASK_DEBUG', 'True'), port=5000)

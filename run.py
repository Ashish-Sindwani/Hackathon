"""Application Entry Point"""

import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

from app import create_app

# Create Flask application
app = create_app(os.getenv('FLASK_ENV', 'development'))

if __name__ == '__main__':
    port = int(os.getenv('SERVER_PORT', 8080))
    debug = os.getenv('FLASK_DEBUG', 'True').lower() == 'true'
    
    print("========================================")
    print("DEWA Store V2.0 - Python Flask Version")
    print("========================================")
    print(f"Starting application on port {port}")
    print(f"Environment: {os.getenv('FLASK_ENV', 'development')}")
    print("========================================")
    
    app.run(host='0.0.0.0', port=port, debug=debug)

from flask import Flask
import psycopg2
import os

app = Flask(__name__)

@app.route('/')
def home():
    return "Main application is healthy"

@app.route('/health')
def health():
    try:
        conn = psycopg2.connect(
            host=os.environ.get('DB_HOST', 'postgres'),
            database=os.environ.get('DB_NAME', 'myapp'),
            user=os.environ.get('DB_USER', 'postgres'),
            password=os.environ.get('DB_PASSWORD', 'mypassword')
        )
        conn.close()
        return {
            "status": "healthy",
            "database": "connected"
        }, 200
    except Exception as e:
        return {
            "status": "unhealthy",
            "database": str(e)
        }, 500

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)

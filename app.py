from flask import Flask, Response
import logging
from prometheus_client import Counter, generate_latest, CONTENT_TYPE_LATEST

app = Flask(__name__)

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)

# Add file handler for Loki via promtail
import os
os.makedirs('/app/logs', exist_ok=True)
file_handler = logging.FileHandler('/app/logs/app.log')
file_handler.setLevel(logging.INFO)
file_formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
file_handler.setFormatter(file_formatter)
logger.addHandler(file_handler)

REQUEST_COUNT = Counter('flask_request_count', 'Total HTTP requests', ['method', 'endpoint'])

@app.route('/')
def home():
    REQUEST_COUNT.labels(method='GET', endpoint='/').inc()
    logger.info('Received request on home page')
    return 'Hello, Monitoring!'

@app.route('/error')
def error():
    logger.error('Error endpoint was called - this is a test error log!')
    REQUEST_COUNT.labels(method='GET', endpoint='/error').inc()
    return 'Error logged (check Loki for error logs)', 500

@app.route('/metrics')
def metrics():
    return Response(generate_latest(), mimetype=CONTENT_TYPE_LATEST)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)

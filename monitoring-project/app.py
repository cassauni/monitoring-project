from flask import Flask
import logging
from prometheus_flask_exporter import PrometheusMetrics

app = Flask(__name__)

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

metrics = PrometheusMetrics(app)
metrics.info('app_info', 'Application info', version='1.0.0')

@app.route('/')
def home():
    logger.info('Received request on home page')
    return 'Hello, Monitoring!'

@app.route('/error')
def error():
    logger.error('Internal server error occurred')
    return 'Error page', 500

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
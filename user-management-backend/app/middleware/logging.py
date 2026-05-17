import logging
from flask import request

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def log_request_info():
    logger.info(f"Request: {request.method} {request.url}")

def log_response_info(response):
    logger.info(f"Response: {response.status}")
    return response

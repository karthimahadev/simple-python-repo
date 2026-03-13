"""
Lambda handler for the simple-python-repo application.

This module defines the entry point for AWS Lambda invocations.
"""

import json
import logging
import os

logger = logging.getLogger(__name__)
logger.setLevel(logging.INFO)


def handler(event: dict, context: object) -> dict:
    """
    Main Lambda handler.

    Processes the incoming event and returns a structured response.
    """
    logger.info("Received event: %s", json.dumps(event))

    function_name = os.environ.get("AWS_LAMBDA_FUNCTION_NAME", "local")
    logger.info("Executing in function: %s", function_name)

    body = event.get("body")
    if isinstance(body, str):
        try:
            body = json.loads(body)
        except json.JSONDecodeError:
            body = {}

    result = process(body or {})

    response = {
        "statusCode": 200,
        "headers": {"Content-Type": "application/json"},
        "body": json.dumps(result),
    }
    logger.info("Returning response: %s", response)
    return response


def process(payload: dict) -> dict:
    """
    Core business logic: echoes the payload with a status field added.
    """
    return {"status": "ok", "payload": payload}

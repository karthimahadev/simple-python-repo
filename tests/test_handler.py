"""Unit tests for src.handler."""

import json

import pytest

from src.handler import handler, process


class TestProcess:
    def test_returns_ok_status(self):
        result = process({"key": "value"})
        assert result["status"] == "ok"

    def test_echoes_payload(self):
        payload = {"action": "ping", "data": [1, 2, 3]}
        result = process(payload)
        assert result["payload"] == payload

    def test_empty_payload(self):
        result = process({})
        assert result == {"status": "ok", "payload": {}}


class TestHandler:
    def _make_context(self):
        """Return a minimal mock Lambda context."""

        class _Ctx:
            function_name = "test-function"
            aws_request_id = "test-request-id"

        return _Ctx()

    def test_returns_200(self):
        event = {"body": json.dumps({"hello": "world"})}
        response = handler(event, self._make_context())
        assert response["statusCode"] == 200

    def test_body_is_json_string(self):
        event = {"body": json.dumps({"x": 1})}
        response = handler(event, self._make_context())
        body = json.loads(response["body"])
        assert body["status"] == "ok"
        assert body["payload"] == {"x": 1}

    def test_missing_body_defaults_to_empty(self):
        response = handler({}, self._make_context())
        assert response["statusCode"] == 200
        body = json.loads(response["body"])
        assert body["payload"] == {}

    def test_malformed_json_body_defaults_to_empty(self):
        event = {"body": "not-valid-json"}
        response = handler(event, self._make_context())
        assert response["statusCode"] == 200
        body = json.loads(response["body"])
        assert body["payload"] == {}

    def test_content_type_header(self):
        response = handler({}, self._make_context())
        assert response["headers"]["Content-Type"] == "application/json"

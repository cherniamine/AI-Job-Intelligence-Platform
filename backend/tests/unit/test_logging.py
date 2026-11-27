import json
import logging

from app.core.logging import JsonFormatter, request_id_var


def test_json_formatter_includes_extra_fields_and_request_id() -> None:
    record = logging.makeLogRecord({"msg": "hello %s", "args": ("world",), "rows": 3})
    token = request_id_var.set("req-1")
    try:
        payload = json.loads(JsonFormatter().format(record))
    finally:
        request_id_var.reset(token)

    assert payload["message"] == "hello world"
    assert payload["rows"] == 3
    assert payload["request_id"] == "req-1"

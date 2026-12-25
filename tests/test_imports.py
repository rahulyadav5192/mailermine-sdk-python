"""Contact import configure payload."""

from __future__ import annotations

import json
from typing import Any

from tests.test_resilience import _client, _response

IMPORT_ID = "11111111-1111-4111-8111-111111111111"

IMPORT_JOB = {
    "success": True,
    "message": "Import configuration saved.",
    "data": {"id": IMPORT_ID, "status": "configured"},
}


def test_configure_sends_csv_header_to_field_mappings() -> None:
    client, history = _client([_response(200, IMPORT_JOB)])

    client.imports.configure(
        IMPORT_ID,
        field_mappings={"Email": "email", "First name": "first_name"},
        duplicate_strategy="update",
    )

    assert history[0]["method"] == "POST"
    assert history[0]["url"].endswith(f"/contacts/imports/{IMPORT_ID}/config")
    body = history[0]["body"]
    payload = json.loads(body) if isinstance(body, (str, bytes, bytearray)) else body
    assert payload["field_mappings"] == {"Email": "email", "First name": "first_name"}
    assert payload["duplicate_strategy"] == "update"


def test_configure_accepts_mappings_alias() -> None:
    client, history = _client([_response(200, IMPORT_JOB)])

    client.imports.configure(IMPORT_ID, mappings={"Email": "email"})

    body: Any = history[0]["body"]
    payload = json.loads(body) if isinstance(body, (str, bytes, bytearray)) else body
    assert payload["field_mappings"] == {"Email": "email"}
    assert "mappings" not in payload

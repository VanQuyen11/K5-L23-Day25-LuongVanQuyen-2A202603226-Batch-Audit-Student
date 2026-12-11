"""Reuse a CVAT login session saved locally, without persisting a password."""

import getpass
import json
import os
from pathlib import Path


SESSION = Path(__file__).resolve().parents[1] / "local" / "cvat_session.json"


def connect(host, user):
    from cvat_sdk import make_client

    password = os.environ.get("CVAT_PASSWORD")
    if password:
        return make_client(host, credentials=(user, password))
    if SESSION.is_file():
        saved = json.loads(SESSION.read_text(encoding="utf-8"))
        if saved.get("host") == host.rstrip("/") and saved.get("user") == user:
            client = make_client(host)
            for name, value in saved["cookies"].items():
                client.api_client.cookies[name] = value
            csrf = saved["cookies"].get("csrftoken")
            if csrf:
                client.api_client.configuration.api_key["csrfHeaderAuth"] = csrf
            return client
    return make_client(host, credentials=(user, getpass.getpass("Mật khẩu CVAT: ")))

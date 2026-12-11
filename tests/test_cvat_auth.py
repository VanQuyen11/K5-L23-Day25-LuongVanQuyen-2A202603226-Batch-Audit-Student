"""Saved sessions must match both host and user and never need a saved password."""

import json
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

from labkit import cvat_auth


def test_saved_session_restores_cookies_only_for_matching_origin(tmp_path):
    session = tmp_path / "session.json"
    session.write_text(json.dumps({"host": "http://localhost:8080", "user": "test",
                                   "cookies": {"sessionid": "fixture", "csrftoken": "csrf"}}))
    client = SimpleNamespace(api_client=SimpleNamespace(cookies={}, configuration=SimpleNamespace(api_key={})))
    with patch.object(cvat_auth, "SESSION", session), patch.dict("os.environ", {}, clear=True), \
            patch("cvat_sdk.make_client", return_value=client) as make:
        assert cvat_auth.connect("http://localhost:8080/", "test") is client
        make.assert_called_once_with("http://localhost:8080/")
        assert client.api_client.cookies["sessionid"] == "fixture"
        assert client.api_client.configuration.api_key["csrfHeaderAuth"] == "csrf"


def test_other_host_never_receives_saved_session(tmp_path):
    session = tmp_path / "session.json"
    session.write_text(json.dumps({"host": "http://localhost:8080", "user": "test",
                                   "cookies": {"sessionid": "fixture"}}))
    with patch.object(cvat_auth, "SESSION", session), patch.dict("os.environ", {}, clear=True), \
            patch("cvat_sdk.make_client") as make, patch("getpass.getpass", return_value="typed"):
        cvat_auth.connect("http://other.example", "test")
        make.assert_called_once_with("http://other.example", credentials=("test", "typed"))


def test_environment_password_still_supports_original_cli(tmp_path):
    with patch.object(cvat_auth, "SESSION", tmp_path / "missing"), \
            patch.dict("os.environ", {"CVAT_PASSWORD": "fixture"}), patch("cvat_sdk.make_client") as make:
        cvat_auth.connect("fake", "u")
        make.assert_called_once_with("fake", credentials=("u", "fixture"))

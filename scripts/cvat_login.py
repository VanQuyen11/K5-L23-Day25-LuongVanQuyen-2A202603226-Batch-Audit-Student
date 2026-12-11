"""Run in the user's terminal to log in; only local session cookies are saved."""

import argparse
import getpass
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from labkit.cvat_auth import SESSION


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--host", default="http://localhost:8080")
    parser.add_argument("--user")
    args = parser.parse_args()
    user = args.user or input("Tên tài khoản CVAT: ").strip()
    if not user:
        parser.error("Cần tên tài khoản CVAT")
    password = getpass.getpass("Mật khẩu CVAT (không hiện ký tự): ")
    try:
        from cvat_sdk import make_client

        with make_client(args.host, credentials=(user, password)) as client:
            tasks = list(client.tasks.list())
            cookies = {name: cookie.value for name, cookie in client.api_client.cookies.items()}
            if not cookies.get("sessionid") or not cookies.get("csrftoken"):
                raise ValueError("CVAT chưa cấp đủ session cookie")
            SESSION.parent.mkdir(parents=True, exist_ok=True)
            SESSION.write_text(json.dumps({"host": args.host.rstrip("/"), "user": user,
                                           "cookies": cookies}), encoding="utf-8")
            print("Đăng nhập thành công. Không lưu mật khẩu; phiên được giữ trong local/.")
            print(f"Có {len(tasks)} task:")
            for task in tasks:
                print(f"  ID {task.id}: {task.name}")
    except Exception as exc:
        # Avoid echoing API response bodies or credentials.
        parser.exit(1, f"Đăng nhập chưa thành công ({type(exc).__name__}). Kiểm tra tài khoản và CVAT.\n")


if __name__ == "__main__":
    main()

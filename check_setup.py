#!/usr/bin/env python3
"""Check Python, starter commands, and optional Day 24 inputs."""

import argparse
import getpass
from importlib import metadata
import json
import os
from pathlib import Path
import re
import subprocess
import sys
from urllib.error import URLError
from urllib.parse import urlsplit
from urllib.request import urlopen


ROOT = Path(__file__).resolve().parent
SCRIPTS = ("session.py", "export_snapshot.py", "checks_starter.py", "audit_report.py")
CVAT_TIMEOUT = 5


def cvat_branch(version):
    match = re.match(r"^v?(\d+)\.(\d+)", version)
    if match is None:
        raise ValueError(f"Không đọc được phiên bản {version!r}.")
    return int(match[1]), int(match[2])


def check_cvat(address, username):
    url = urlsplit(address)
    if (url.scheme not in {"http", "https"} or not url.hostname or url.username
            or url.query or url.fragment):
        raise ValueError("Dùng địa chỉ gốc CVAT bắt đầu bằng http:// hoặc https://.")

    host = address.rstrip("/")
    try:
        with urlopen(host + "/api/server/about", timeout=CVAT_TIMEOUT) as response:
            about = json.load(response)
    except (URLError, OSError, ValueError) as exc:
        raise ValueError(f"Không đọc được phiên bản CVAT. Kiểm tra địa chỉ và bật CVAT local ({exc}).") from None
    server_version = about.get("version") if isinstance(about, dict) else None
    if not isinstance(server_version, str):
        raise ValueError("API /api/server/about không trả trường version hợp lệ.")
    branch = cvat_branch(server_version)
    if not (2, 83) <= branch < (3, 0):
        raise ValueError(f"CVAT {server_version} nằm ngoài nhánh 2.x từ 2.83 mà lab hỗ trợ.")

    pin = f'python -m pip install -r requirements.txt "cvat-sdk=={branch[0]}.{branch[1]}.*"'
    try:
        sdk_version = metadata.version("cvat-sdk")
    except metadata.PackageNotFoundError:
        raise ValueError(f"Chưa có CVAT SDK trong môi trường Python này. Chạy {pin}") from None
    if cvat_branch(sdk_version) != branch:
        raise ValueError(f"CVAT {server_version} lệch nhánh với SDK {sdk_version}. Chạy {pin}")

    from cvat_sdk.api_client import ApiClient, Configuration, models
    from cvat_sdk.api_client.exceptions import ApiException
    from urllib3.exceptions import HTTPError

    try:
        password = os.environ.get("CVAT_PASSWORD") or getpass.getpass("Mật khẩu CVAT: ")
    except EOFError:
        raise ValueError("Không đọc được mật khẩu CVAT. Chạy lệnh trong terminal tương tác.") from None

    stage = "Đăng nhập CVAT"
    try:
        with ApiClient(Configuration(host=host)) as client:
            client.auth_api.create_login(
                models.LoginSerializerExRequest(username=username, password=password),
                _request_timeout=CVAT_TIMEOUT,
            )
            stage = "API task CVAT"
            client.tasks_api.list(page_size=1, _request_timeout=CVAT_TIMEOUT)
    except (ApiException, HTTPError, OSError) as exc:
        status = getattr(exc, "status", None)
        detail = f"HTTP {status}" if status else type(exc).__name__
        hint = ("Kiểm tra tên đăng nhập và mật khẩu." if status in {400, 401, 403}
                else "Đợi CVAT local khởi động xong rồi chạy lại.")
        raise ValueError(f"{stage} chưa sẵn sàng ({detail}). {hint}") from None
    return f"CVAT {server_version}, SDK {sdk_version}. Đăng nhập và API task hoạt động."


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data-vf", type=Path, help="Thư mục Data-VF cục bộ")
    parser.add_argument("--cvat-url", help="Địa chỉ gốc của CVAT")
    parser.add_argument("--cvat-user", help="Tên đăng nhập CVAT local")
    args = parser.parse_args()
    if sys.version_info < (3, 11):
        parser.exit(1, "Cần Python 3.11 trở lên.\n")
    if bool(args.cvat_url) != bool(args.cvat_user):
        parser.error("Dùng --cvat-url và --cvat-user cùng nhau để kiểm API task.")

    problems = []
    for script in SCRIPTS:
        result = subprocess.run(
            [sys.executable, "-X", "utf8", str(ROOT / "scripts" / script), "--help"],
            capture_output=True, text=True, encoding="utf-8",
            env={**os.environ, "PYTHONIOENCODING": "utf-8"},
        )
        if result.returncode:
            details = result.stderr.strip().splitlines()
            problems.append(f"{script}: {details[-1] if details else result.returncode}")
    if args.data_vf and not any(args.data_vf.glob("sequence_*/lidar/*.bin")):
        problems.append("Thư mục Data-VF thiếu sequence_*/lidar/*.bin.")
    cvat_result = None
    if args.cvat_url:
        try:
            cvat_result = check_cvat(args.cvat_url, args.cvat_user)
        except ValueError as exc:
            problems.append(str(exc))
    if problems:
        for issue in problems:
            print(f"✗ {issue}", file=sys.stderr)
        parser.exit(1, "Chưa sẵn sàng. Xử lý các mục trên rồi chạy lại.\n")
    if cvat_result:
        print(cvat_result)
    print("Sẵn sàng. Các lệnh starter mở được.")
    if not (args.data_vf and args.cvat_url):
        print("Kiểm thêm bằng --cvat-url http://localhost:8080 --cvat-user TEN_DANG_NHAP "
              '--data-vf "DUONG_DAN_DATA_VF".')


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")
    main()

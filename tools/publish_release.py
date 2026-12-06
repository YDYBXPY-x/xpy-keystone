#!/usr/bin/env python3
"""Upload one verified ZIP to the matching Gitee release."""

from __future__ import annotations

import hashlib
import json
import os
import sys
import urllib.error
import urllib.parse
import urllib.request

OWNER = "ydybxpy"
REPO = "xpy-keystone"
API = "https://gitee.com/api/v5"


def request(url: str, *, method: str = "GET", body: bytes | None = None,
            content_type: str = "") -> bytes:
    headers = {"Accept": "application/json", "User-Agent": "XPY-Keystone-release/1.0"}
    if content_type:
        headers["Content-Type"] = content_type
    req = urllib.request.Request(url, data=body, headers=headers, method=method)
    try:
        with urllib.request.urlopen(req, timeout=90) as response:
            return response.read()
    except urllib.error.HTTPError as exc:
        detail = exc.read().decode("utf-8", "replace")[:800]
        raise RuntimeError(f"Gitee API HTTP {exc.code}: {detail}") from exc


def api_url(path: str, token: str, **params: str) -> str:
    query = urllib.parse.urlencode({"access_token": token, **params})
    return f"{API}/repos/{OWNER}/{REPO}/{path}?{query}"


def fetch_release(version: str, token: str) -> dict | None:
    raw = request(api_url("releases", token, page="1", per_page="100"))
    for item in json.loads(raw.decode("utf-8")):
        if item.get("tag_name") == version:
            return item
    return None


def create_release(version: str, notes: str, token: str) -> dict:
    fields = urllib.parse.urlencode({
        "access_token": token,
        "tag_name": version,
        "name": version,
        "body": notes,
        "target_commitish": "master",
        "prerelease": "true" if "beta" in version.lower() else "false",
    }).encode("utf-8")
    raw = request(f"{API}/repos/{OWNER}/{REPO}/releases", method="POST", body=fields,
                  content_type="application/x-www-form-urlencoded")
    return json.loads(raw.decode("utf-8"))


def upload_asset(release_id: int, filename: str, blob: bytes, token: str) -> None:
    boundary = "----xpy-release-boundary-7MA4YWxkTrZu0gW"
    body = (
        f"--{boundary}\r\n"
        f'Content-Disposition: form-data; name="file"; filename="{filename}"\r\n'
        "Content-Type: application/octet-stream\r\n\r\n"
    ).encode() + blob + f"\r\n--{boundary}--\r\n".encode()
    url = api_url(f"releases/{release_id}/attach_files", token)
    raw = request(url, method="POST", body=body,
                  content_type=f"multipart/form-data; boundary={boundary}")
    try:
        result = json.loads(raw.decode("utf-8"))
    except Exception as exc:
        raise RuntimeError(f"Gitee upload returned invalid JSON: {raw[:300]!r}") from exc
    if isinstance(result, dict) and result.get("message") and result.get("status"):
        raise RuntimeError(f"Gitee upload failed: {result.get('message')}")


def existing_asset(release: dict, filename: str) -> dict | None:
    for asset in release.get("assets", []):
        if asset.get("name") == filename:
            return asset
    return None


def remote_sha(asset: dict) -> str:
    url = asset.get("browser_download_url")
    if not url:
        raise RuntimeError(f"Gitee asset {asset.get('name')} has no download URL")
    raw = request(url)
    if asset["name"].endswith(".sha256"):
        return raw.decode("utf-8", "replace").split()[0].lower()
    return hashlib.sha256(raw).hexdigest()


def main() -> None:
    token = os.environ.get("GITEE_TOKEN", "").strip()
    version = os.environ.get("VERSION", "").strip()
    notes = os.environ.get("NOTES", "")
    zip_path = os.environ.get("ZIP_PATH", "").strip()
    sha_path = os.environ.get("SHA_PATH", "").strip()
    if not token or not version or not zip_path:
        raise SystemExit("GITEE_TOKEN, VERSION and ZIP_PATH are required")
    if not os.path.isfile(zip_path):
        raise SystemExit(f"ZIP does not exist: {zip_path}")

    with open(zip_path, "rb") as stream:
        zip_blob = stream.read()
    if not zip_blob.startswith(b"PK\x03\x04"):
        raise SystemExit("asset is not a ZIP archive")
    local_sha = hashlib.sha256(zip_blob).hexdigest()
    if sha_path:
        with open(sha_path, "w", encoding="utf-8") as stream:
            stream.write(f"{local_sha}  {os.path.basename(zip_path)}\n")

    release = fetch_release(version, token)
    if release is None:
        release = create_release(version, notes, token)
    release_id = release.get("id")
    if not release_id:
        raise RuntimeError("Gitee release response has no id")

    zip_name = os.path.basename(zip_path)
    current_zip = existing_asset(release, zip_name)
    if current_zip:
        if remote_sha(current_zip) != local_sha:
            raise RuntimeError(f"existing Gitee asset differs: {zip_name}; refusing inconsistent release")
    else:
        upload_asset(release_id, zip_name, zip_blob, token)

    uploaded = [zip_name]
    if sha_path:
        sha_name = os.path.basename(sha_path)
        with open(sha_path, "rb") as stream:
            sha_blob = stream.read()
        current_sha = existing_asset(release, sha_name)
        if current_sha:
            if remote_sha(current_sha) != local_sha:
                raise RuntimeError(f"existing Gitee checksum differs: {sha_name}")
        else:
            upload_asset(release_id, sha_name, sha_blob, token)
        uploaded.append(sha_name)

    print(json.dumps({"version": version, "sha256": local_sha,
                      "gitee_release_id": release_id, "verified_assets": uploaded},
                     ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        print(f"publish failed: {exc}", file=sys.stderr)
        raise SystemExit(1)

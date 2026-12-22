import importlib.util
import ipaddress
import json
import mimetypes
import secrets
import shutil
import subprocess
import sys
import tempfile
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import quote, unquote, urlparse
from urllib.request import HTTPRedirectHandler, Request, build_opener

BASE_DIR = Path(__file__).resolve().parent
HOST = "127.0.0.1"
PORT = 8765
MAX_BODY_SIZE = 1024 * 1024
DOWNLOAD_TTL_SECONDS = 3600
ALLOWED_DOMAINS = {
    "youtube.com",
    "youtu.be",
    "instagram.com",
    "facebook.com",
    "fb.watch",
}
PLATFORM_DOMAINS = {
    "youtube": {"youtube.com", "youtu.be"},
    "instagram": {"instagram.com"},
    "facebook": {"facebook.com", "fb.watch"},
}
IMAGE_EXTENSIONS = {".jpg", ".jpeg", ".png", ".webp"}
DOWNLOADS = {}
DOWNLOADS_LOCK = threading.Lock()


class DownloadError(Exception):
    def __init__(self, message, status=400):
        super().__init__(message)
        self.status = status


def host_matches(host, domain):
    return host == domain or host.endswith("." + domain)


def normalize_url(raw_url):
    if not isinstance(raw_url, str):
        raise DownloadError("Geçerli bir link gönderin.")
    value = raw_url.strip()
    if not value:
        raise DownloadError("Lütfen bir link girin.")
    if len(value) > 2048:
        raise DownloadError("Link çok uzun.")
    if "://" not in value:
        value = "https://" + value
    parsed = urlparse(value)
    if parsed.scheme not in {"http", "https"} or not parsed.hostname:
        raise DownloadError("Geçerli bir link girin.")
    if parsed.username or parsed.password:
        raise DownloadError("Linkte kullanıcı bilgisi kullanılamaz.")
    host = parsed.hostname.lower().rstrip(".")
    if not any(host_matches(host, domain) for domain in ALLOWED_DOMAINS):
        raise DownloadError("Yalnızca YouTube, Instagram ve Facebook linkleri desteklenir.")
    return value


def detect_platform(url):
    host = urlparse(url).hostname.lower().rstrip(".")
    for platform, domains in PLATFORM_DOMAINS.items():
        if any(host_matches(host, domain) for domain in domains):
            return platform
    return None


def ensure_yt_dlp():
    if importlib.util.find_spec("yt_dlp") is None:
        raise DownloadError(
            "yt-dlp kurulu değil. README'deki kurulum adımlarını uygulayın.",
            500,
        )


def run_yt_dlp(args, timeout):
    ensure_yt_dlp()
    command = [
        sys.executable,
        "-m",
        "yt_dlp",
        "--no-playlist",
        "--no-warnings",
        "--quiet",
    ] + args
    try:
        result = subprocess.run(
            command,
            capture_output=True,
            text=True,
            timeout=timeout,
        )
    except subprocess.TimeoutExpired as exc:
        raise DownloadError("İndirme süresi doldu. Tekrar deneyin.", 504) from exc
    if result.returncode != 0:
        lines = (result.stderr or result.stdout).strip().splitlines()
        if lines:
            print(lines[-1], file=sys.stderr)
        raise DownloadError(
            "İçerik indirilemedi. Linki kontrol edip tekrar deneyin.",
            502,
        )
    return result.stdout


def find_photo_url(info):
    if not isinstance(info, dict):
        return None
    url = info.get("url")
    if isinstance(url, str) and Path(urlparse(url).path.lower()).suffix in IMAGE_EXTENSIONS:
        return url
    thumbnail = info.get("thumbnail")
    if isinstance(thumbnail, str) and thumbnail:
        return thumbnail
    entries = info.get("entries")
    if isinstance(entries, list):
        for entry in entries:
            found = find_photo_url(entry)
            if found:
                return found
    return None


def validate_remote_url(url):
    parsed = urlparse(url)
    if parsed.scheme != "https" or not parsed.hostname:
        raise DownloadError("Fotoğraf adresi güvenli değil.", 502)
    host = parsed.hostname.lower()
    if host == "localhost" or host.endswith(".localhost"):
        raise DownloadError("Fotoğraf adresi güvenli değil.", 502)
    try:
        address = ipaddress.ip_address(host)
    except ValueError:
        return
    if not address.is_global:
        raise DownloadError("Fotoğraf adresi güvenli değil.", 502)


class SafeRedirectHandler(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        validate_remote_url(newurl)
        return super().redirect_request(req, fp, code, msg, headers, newurl)


def download_photo(info, temp_dir):
    photo_url = find_photo_url(info)
    if not photo_url:
        raise DownloadError("Bu gönderiden fotoğraf bulunamadı.", 404)
    validate_remote_url(photo_url)
    opener = build_opener(SafeRedirectHandler())
    request = Request(photo_url, headers={"User-Agent": "Mozilla/5.0"})
    try:
        with opener.open(request, timeout=60) as response:
            content_type = response.headers.get_content_type()
            extension = {
                "image/jpeg": ".jpg",
                "image/png": ".png",
                "image/webp": ".webp",
            }.get(content_type)
            if extension is None:
                extension = Path(urlparse(photo_url).path).suffix.lower()
            if extension not in IMAGE_EXTENSIONS:
                extension = ".jpg"
            destination = temp_dir / ("photo" + extension)
            with destination.open("wb") as output:
                shutil.copyfileobj(response, output)
    except DownloadError:
        raise
    except Exception as exc:
        raise DownloadError("Fotoğraf indirilemedi.", 502) from exc
    return destination


def download_video(url, temp_dir):
    output_template = str(temp_dir / "%(title).100s-%(id)s.%(ext)s")
    stdout = run_yt_dlp(
        [
            "--format",
            "bv*[ext=mp4]+ba[ext=m4a]/b[ext=mp4]/bv*+ba/b",
            "--restrict-filenames",
            "--outtmpl",
            output_template,
            "--print",
            "after_move:filepath",
            url,
        ],
        timeout=600,
    )
    for line in reversed(stdout.splitlines()):
        candidate = Path(line.strip())
        if not candidate.is_absolute():
            candidate = temp_dir / candidate
        if candidate.is_file() and candidate.resolve().parent == temp_dir.resolve():
            return candidate
    files = [
        path
        for path in temp_dir.iterdir()
        if path.is_file() and path.suffix not in {".part", ".ytdl"}
    ]
    if not files:
        raise DownloadError("İndirilen dosya bulunamadı.", 502)
    return max(files, key=lambda path: path.stat().st_size)


def cleanup_stale_downloads():
    now = time.time()
    with DOWNLOADS_LOCK:
        stale_tokens = [
            token
            for token, item in DOWNLOADS.items()
            if now - item["created"] > DOWNLOAD_TTL_SECONDS
        ]
        stale_items = [DOWNLOADS.pop(token) for token in stale_tokens]
    for item in stale_items:
        shutil.rmtree(item["directory"], ignore_errors=True)


def prepare_download(url, mode):
    if mode not in {"video", "photo"}:
        raise DownloadError("Geçerli bir indirme türü seçin.")
    normalized = normalize_url(url)
    platform = detect_platform(normalized)
    if mode == "photo" and platform not in {"instagram", "facebook"}:
        raise DownloadError("Foto indirme Instagram ve Facebook için desteklenir.")
    cleanup_stale_downloads()
    temp_dir = Path(tempfile.mkdtemp(prefix="metero-indirme-"))
    try:
        if mode == "photo":
            stdout = run_yt_dlp(
                ["--dump-single-json", "--skip-download", normalized],
                timeout=90,
            )
            try:
                info = json.loads(stdout)
            except json.JSONDecodeError as exc:
                raise DownloadError("Fotoğraf bilgileri okunamadı.", 502) from exc
            file_path = download_photo(info, temp_dir)
        else:
            file_path = download_video(normalized, temp_dir)
    except Exception:
        shutil.rmtree(temp_dir, ignore_errors=True)
        raise
    token = secrets.token_urlsafe(16)
    with DOWNLOADS_LOCK:
        DOWNLOADS[token] = {
            "path": str(file_path),
            "directory": str(temp_dir),
            "created": time.time(),
        }
    return token, file_path.name


class Handler(BaseHTTPRequestHandler):
    server_version = "MeteroIndirme/1.0"

    def send_json(self, status, payload):
        body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

    def serve_index(self):
        content = (BASE_DIR / "index.html").read_bytes()
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(content)))
        self.end_headers()
        self.wfile.write(content)

    def serve_file(self, token):
        with DOWNLOADS_LOCK:
            item = DOWNLOADS.pop(token, None)
        if not item:
            self.send_json(404, {"error": "İndirme bağlantısı bulunamadı."})
            return
        path = Path(item["path"])
        try:
            if not path.is_file():
                self.send_json(404, {"error": "Dosya bulunamadı."})
                return
            content_type = mimetypes.guess_type(path.name)[0] or "application/octet-stream"
            self.send_response(200)
            self.send_header("Content-Type", content_type)
            self.send_header("Content-Length", str(path.stat().st_size))
            self.send_header(
                "Content-Disposition",
                f"attachment; filename*=UTF-8''{quote(path.name)}",
            )
            self.send_header("Cache-Control", "no-store")
            self.end_headers()
            with path.open("rb") as source:
                shutil.copyfileobj(source, self.wfile)
        except (BrokenPipeError, ConnectionResetError):
            pass
        finally:
            shutil.rmtree(item["directory"], ignore_errors=True)

    def do_GET(self):
        path = urlparse(self.path).path
        if path in {"/", "/index.html"}:
            self.serve_index()
            return
        if path == "/health":
            self.send_json(200, {"ok": True})
            return
        if path.startswith("/api/file/"):
            self.serve_file(unquote(path.rsplit("/", 1)[-1]))
            return
        self.send_json(404, {"error": "Sayfa bulunamadı."})

    def do_POST(self):
        if urlparse(self.path).path != "/api/download":
            self.send_json(404, {"error": "Sayfa bulunamadı."})
            return
        try:
            length = int(self.headers.get("Content-Length", "0"))
            if length <= 0 or length > MAX_BODY_SIZE:
                raise DownloadError("Geçersiz istek.")
            payload = json.loads(self.rfile.read(length))
            if not isinstance(payload, dict):
                raise DownloadError("Geçersiz istek.")
            token, filename = prepare_download(
                payload.get("url"),
                payload.get("mode", "video"),
            )
            self.send_json(
                200,
                {"url": "/api/file/" + quote(token), "filename": filename},
            )
        except DownloadError as exc:
            self.send_json(exc.status, {"error": str(exc)})
        except (json.JSONDecodeError, ValueError):
            self.send_json(400, {"error": "Geçersiz istek."})
        except Exception:
            self.send_json(500, {"error": "Beklenmeyen bir hata oluştu."})


def main():
    cleanup_stale_downloads()
    server = ThreadingHTTPServer((HOST, PORT), Handler)
    print(f"http://{HOST}:{PORT}")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()
        with DOWNLOADS_LOCK:
            items = list(DOWNLOADS.values())
            DOWNLOADS.clear()
        for item in items:
            shutil.rmtree(item["directory"], ignore_errors=True)


if __name__ == "__main__":
    main()

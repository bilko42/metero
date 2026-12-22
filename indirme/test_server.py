import unittest

from server import DownloadError, detect_platform, find_photo_url, normalize_url, validate_remote_url


class ServerTests(unittest.TestCase):
    def test_normalizes_youtube_url(self):
        self.assertEqual(normalize_url("youtu.be/abc123"), "https://youtu.be/abc123")

    def test_rejects_unsupported_domain(self):
        with self.assertRaises(DownloadError):
            normalize_url("https://example.com/video")

    def test_rejects_credentials(self):
        with self.assertRaises(DownloadError):
            normalize_url("https://user:pass@instagram.com/p/abc")

    def test_detects_platform(self):
        self.assertEqual(
            detect_platform(normalize_url("https://www.youtube.com/watch?v=abc")),
            "youtube",
        )
        self.assertEqual(
            detect_platform(normalize_url("https://instagram.com/p/abc")),
            "instagram",
        )
        self.assertEqual(
            detect_platform(normalize_url("https://fb.watch/abc")),
            "facebook",
        )

    def test_finds_photo_url(self):
        info = {"entries": [{"thumbnail": "https://cdn.example.com/photo.jpg"}]}
        self.assertEqual(find_photo_url(info), "https://cdn.example.com/photo.jpg")

    def test_rejects_private_photo_url(self):
        with self.assertRaises(DownloadError):
            validate_remote_url("https://127.0.0.1/photo.jpg")


if __name__ == "__main__":
    unittest.main()

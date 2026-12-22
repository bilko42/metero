import unittest

from server import DownloadError, detect_platform, find_photo_url, normalize_url, validate_remote_url


class ServerTests(unittest.TestCase):
    def test_normalizes_instagram_url(self):
        self.assertEqual(
            normalize_url("instagram.com/p/abc123"),
            "https://instagram.com/p/abc123",
        )

    def test_rejects_unsupported_domains(self):
        urls = (
            "https://example.com/video",
            "https://www.youtube.com/watch?v=abc",
            "https://www.facebook.com/watch/?v=abc",
        )
        for url in urls:
            with self.subTest(url=url), self.assertRaises(DownloadError):
                normalize_url(url)

    def test_rejects_credentials(self):
        with self.assertRaises(DownloadError):
            normalize_url("https://user:pass@instagram.com/p/abc")

    def test_detects_platform(self):
        self.assertEqual(
            detect_platform(normalize_url("https://instagram.com/p/abc")),
            "instagram",
        )
        self.assertIsNone(detect_platform("https://www.youtube.com/watch?v=abc"))

    def test_finds_photo_url(self):
        info = {"entries": [{"thumbnail": "https://cdn.example.com/photo.jpg"}]}
        self.assertEqual(find_photo_url(info), "https://cdn.example.com/photo.jpg")

    def test_rejects_private_photo_url(self):
        with self.assertRaises(DownloadError):
            validate_remote_url("https://127.0.0.1/photo.jpg")


if __name__ == "__main__":
    unittest.main()

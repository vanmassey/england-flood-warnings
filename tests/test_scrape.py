import unittest

from scrape import normalize


class NormalizeTests(unittest.TestCase):
    def test_excludes_no_longer_in_force_and_sorts_warnings(self):
        result = normalize(
            {
                "items": [
                    {"@id": "b", "severityLevel": 2, "floodArea": {"county": "Yorkshire"}},
                    {"@id": "old", "severityLevel": 4},
                    {"@id": "a", "severityLevel": 1, "floodArea": {"notation": "A"}},
                ]
            }
        )
        self.assertEqual([item["id"] for item in result["warnings"]], ["a", "b"])
        self.assertEqual(result["warnings"][0]["area"], "A")

    def test_rejects_unexpected_response(self):
        with self.assertRaisesRegex(ValueError, "items list"):
            normalize({})


if __name__ == "__main__":
    unittest.main()

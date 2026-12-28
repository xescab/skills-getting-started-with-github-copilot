import unittest

from fastapi.testclient import TestClient

from src.app import activities, app


class UnregisterParticipantTests(unittest.TestCase):
    activity_name = "Unregister Test Activity"

    def setUp(self):
        self.previous_activity = activities.get(self.activity_name)
        activities[self.activity_name] = {
            "participants": ["student@mergington.edu", "other@mergington.edu"]
        }
        self.client = TestClient(app)

    def tearDown(self):
        self.client.close()
        if self.previous_activity is None:
            activities.pop(self.activity_name, None)
        else:
            activities[self.activity_name] = self.previous_activity

    def test_unregisters_participant_case_insensitively(self):
        response = self.client.delete(
            f"/activities/{self.activity_name}/participants",
            params={"email": "STUDENT@mergington.edu"},
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(
            activities[self.activity_name]["participants"],
            ["other@mergington.edu"],
        )

    def test_returns_not_found_for_unregistered_participant(self):
        response = self.client.delete(
            f"/activities/{self.activity_name}/participants",
            params={"email": "missing@mergington.edu"},
        )

        self.assertEqual(response.status_code, 404)


if __name__ == "__main__":
    unittest.main()

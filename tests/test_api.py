import os
import unittest
from pathlib import Path

from fastapi.testclient import TestClient

os.environ["DATABASE_URL"] = "sqlite:///./test_analog.db"

from app.db.base import Base
from app.db.session import engine
from app.main import app


class AnalogApiTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.client = TestClient(app)

    def setUp(self) -> None:
        Base.metadata.drop_all(bind=engine)
        Base.metadata.create_all(bind=engine)

    def register_user(self, email: str, password: str = "secret123") -> dict:
        response = self.client.post(
            "/api/v1/auth/register",
            json={"email": email, "password": password},
        )
        self.assertEqual(response.status_code, 201)
        return response.json()

    def auth_headers(self, token: str) -> dict[str, str]:
        return {"Authorization": f"Bearer {token}"}

    def create_profile(self, headers: dict[str, str], first_name: str) -> None:
        response = self.client.put(
            "/api/v1/profile/me",
            headers=headers,
            json={
                "first_name": first_name,
                "age_range": "22-25",
                "bio": f"{first_name} bio",
                "profile_photo_url": None,
                "interests": ["coffee"],
                "skills_offered": ["python"],
                "skills_wanted": ["guitar"],
            },
        )
        self.assertEqual(response.status_code, 200)

    def verify_user(self, headers: dict[str, str]) -> None:
        response = self.client.post("/api/v1/verification/start", headers=headers)
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()["status"], "verified")

    def set_presence(
        self,
        headers: dict[str, str],
        intent: str,
        latitude: float,
        longitude: float,
    ) -> None:
        response = self.client.put(
            "/api/v1/presence/me",
            headers=headers,
            json={
                "is_active": True,
                "intent": intent,
                "latitude": latitude,
                "longitude": longitude,
                "visible_minutes": 60,
            },
        )
        self.assertEqual(response.status_code, 200)

    def test_auth_profile_presence_and_trust_flow(self) -> None:
        user = self.register_user("flow1@example.com")
        headers = self.auth_headers(user["access_token"])

        me = self.client.get("/api/v1/auth/me", headers=headers)
        self.assertEqual(me.status_code, 200)
        self.assertEqual(me.json()["email"], "flow1@example.com")

        self.create_profile(headers, "Flow1")
        self.verify_user(headers)
        self.set_presence(headers, "coffee_chat", 12.9716, 77.5946)

        trust = self.client.get("/api/v1/trust/me", headers=headers)
        self.assertEqual(trust.status_code, 200)
        self.assertEqual(trust.json()["completed_meetup_count"], 0)
        self.assertTrue(trust.json()["verified"])

    def test_discovery_and_meetup_completion_updates_trust(self) -> None:
        user1 = self.register_user("u1@example.com")
        user2 = self.register_user("u2@example.com")
        headers1 = self.auth_headers(user1["access_token"])
        headers2 = self.auth_headers(user2["access_token"])

        self.create_profile(headers1, "User1")
        self.create_profile(headers2, "User2")
        self.verify_user(headers1)
        self.verify_user(headers2)
        self.set_presence(headers1, "skill_swap", 12.9716, 77.5946)
        self.set_presence(headers2, "skill_swap", 12.9720, 77.5948)

        discovery = self.client.get(
            "/api/v1/discovery/nearby?lat=12.9716&lng=77.5946&radius_km=5&intent=skill_swap",
            headers=headers1,
        )
        self.assertEqual(discovery.status_code, 200)
        results = discovery.json()["results"]
        self.assertEqual(len(results), 1)
        self.assertEqual(results[0]["user_id"], user2["user_id"])

        meetup = self.client.post(
            "/api/v1/meetups",
            headers=headers1,
            json={
                "recipient_user_id": user2["user_id"],
                "intent": "skill_swap",
                "message": "trade python for guitar",
                "time_preference": "today evening",
                "suggested_place_name": "Public Library",
            },
        )
        self.assertEqual(meetup.status_code, 201)
        meetup_id = meetup.json()["meetup_id"]

        accept = self.client.post(f"/api/v1/meetups/{meetup_id}/accept", headers=headers2)
        self.assertEqual(accept.status_code, 200)

        confirm1 = self.client.post(
            f"/api/v1/meetups/{meetup_id}/confirm-completed",
            headers=headers1,
        )
        confirm2 = self.client.post(
            f"/api/v1/meetups/{meetup_id}/confirm-completed",
            headers=headers2,
        )
        self.assertEqual(confirm1.status_code, 200)
        self.assertEqual(confirm2.status_code, 200)

        trust1 = self.client.get("/api/v1/trust/me", headers=headers1)
        trust2 = self.client.get("/api/v1/trust/me", headers=headers2)
        self.assertEqual(trust1.status_code, 200)
        self.assertEqual(trust2.status_code, 200)
        self.assertEqual(trust1.json()["completed_meetup_count"], 1)
        self.assertEqual(trust2.json()["completed_meetup_count"], 1)
        self.assertEqual(trust1.json()["completed_skill_swap_count"], 1)
        self.assertEqual(trust2.json()["completed_skill_swap_count"], 1)


if __name__ == "__main__":
    unittest.main()

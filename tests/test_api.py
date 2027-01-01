
from datetime import datetime
from types import SimpleNamespace

from fastapi.testclient import TestClient

from src.api.main import app


client = TestClient(app)


def test_root_endpoint():
    response = client.get("/")

    assert response.status_code == 200
    assert response.json()["status"] == "running"


def test_health_endpoint(monkeypatch):
    class FakeCursor:
        def execute(self, query):
            pass

        def fetchone(self):
            return (1,)

        def __enter__(self):
            return self

        def __exit__(self, *args):
            pass

    class FakeConnection:
        def cursor(self):
            return FakeCursor()

        def __enter__(self):
            return self

        def __exit__(self, *args):
            pass

    monkeypatch.setattr(
        "src.api.main.get_db_connection",
        lambda: FakeConnection(),
    )

    response = client.get("/api/health")

    assert response.status_code == 200
    assert response.json()["database_status"] == "connected"


def test_activity_events_endpoint(monkeypatch):
    class FakeCursor:
        description = [
            SimpleNamespace(name="event_id"),
            SimpleNamespace(name="developer_id"),
            SimpleNamespace(name="tool_name"),
            SimpleNamespace(name="event_type"),
            SimpleNamespace(name="event_time"),
            SimpleNamespace(name="duration_seconds"),
            SimpleNamespace(name="project_id"),
        ]

        def execute(self, query, params):
            self.params = params

        def fetchall(self):
            return [
                (
                    "E1",
                    "DEV1",
                    "VS Code",
                    "coding",
                    datetime(2026, 12, 29, 10, 0, 0),
                    300.0,
                    "P1",
                )
            ]

        def __enter__(self):
            return self

        def __exit__(self, *args):
            pass

    class FakeConnection:
        def cursor(self):
            return FakeCursor()

        def __enter__(self):
            return self

        def __exit__(self, *args):
            pass

    monkeypatch.setattr(
        "src.api.main.get_db_connection",
        lambda: FakeConnection(),
    )

    response = client.get("/api/events?limit=10")

    assert response.status_code == 200
    assert response.json()["total_events"] == 1
    assert response.json()["events"][0]["developer_id"] == "DEV1"


def test_developer_analytics_endpoint(monkeypatch):
    class FakeCursor:
        description = [
            SimpleNamespace(name="event_id"),
            SimpleNamespace(name="developer_id"),
            SimpleNamespace(name="tool_name"),
            SimpleNamespace(name="event_type"),
            SimpleNamespace(name="event_time"),
            SimpleNamespace(name="duration_seconds"),
            SimpleNamespace(name="project_id"),
        ]

        def execute(self, query):
            pass

        def fetchall(self):
            return [
                (
                    "E1", "DEV1", "VS Code", "coding",
                    datetime(2026, 12, 29, 10, 0, 0), 300.0, "P1",
                ),
                (
                    "E2", "DEV1", "GitHub", "commit",
                    datetime(2026, 12, 29, 10, 10, 0), 600.0, "P1",
                ),
            ]

        def __enter__(self):
            return self

        def __exit__(self, *args):
            pass

    class FakeConnection:
        def cursor(self):
            return FakeCursor()

        def __enter__(self):
            return self

        def __exit__(self, *args):
            pass

    monkeypatch.setattr(
        "src.api.main.get_db_connection",
        lambda: FakeConnection(),
    )

    response = client.get("/api/analytics/developers")

    assert response.status_code == 200

    data = response.json()

    assert data["total_developers"] == 1
    assert data["developers"][0]["developer_id"] == "DEV1"
    assert data["developers"][0]["total_events"] == 2
    assert data["developers"][0]["total_duration_seconds"] == 900.0


def test_flow_session_analytics_endpoint(monkeypatch):
    class FakeCursor:
        description = [
            SimpleNamespace(name="developer_id"),
            SimpleNamespace(name="tool_name"),
            SimpleNamespace(name="event_time"),
            SimpleNamespace(name="duration_seconds"),
        ]

        def execute(self, query):
            pass

        def fetchall(self):
            return [
                (
                    "DEV1",
                    "VS Code",
                    datetime(2026, 12, 29, 10, 0, 0),
                    300.0,
                ),
                (
                    "DEV1",
                    "GitHub",
                    datetime(2026, 12, 29, 10, 10, 0),
                    600.0,
                ),
            ]

        def __enter__(self):
            return self

        def __exit__(self, *args):
            pass

    class FakeConnection:
        def cursor(self):
            return FakeCursor()

        def __enter__(self):
            return self

        def __exit__(self, *args):
            pass

    monkeypatch.setattr(
        "src.api.main.get_db_connection",
        lambda: FakeConnection(),
    )

    response = client.get("/api/analytics/flow-sessions")

    assert response.status_code == 200

    data = response.json()

    assert data["total_sessions"] == 1
    assert data["sessions"][0]["developer_id"] == "DEV1"
    assert data["sessions"][0]["total_events"] == 2
    assert data["sessions"][0]["active_duration_seconds"] == 900.0

def test_cognitive_load_analytics_endpoint(monkeypatch):
    class FakeCursor:
        description = [
            SimpleNamespace(name="developer_id"),
            SimpleNamespace(name="tool_name"),
            SimpleNamespace(name="event_time"),
            SimpleNamespace(name="duration_seconds"),
        ]

        def execute(self, query):
            pass

        def fetchall(self):
            return [
                (
                    "DEV1",
                    "VS Code",
                    datetime(2026, 12, 29, 10, 0, 0),
                    300.0,
                ),
                (
                    "DEV1",
                    "GitHub",
                    datetime(2026, 12, 29, 10, 10, 0),
                    600.0,
                ),
            ]

        def __enter__(self):
            return self

        def __exit__(self, *args):
            pass

    class FakeConnection:
        def cursor(self):
            return FakeCursor()

        def __enter__(self):
            return self

        def __exit__(self, *args):
            pass

    monkeypatch.setattr(
        "src.api.main.get_db_connection",
        lambda: FakeConnection(),
    )

    response = client.get(
        "/api/analytics/cognitive-load"
    )

    assert response.status_code == 200

    data = response.json()

    assert data["total_developers"] == 1
    assert data["developers"][0]["developer_id"] == "DEV1"
    assert data["developers"][0]["total_events"] == 2
    assert 0 <= data["developers"][0]["estimated_load_score"] <= 100
    assert "not a direct measurement" in data["note"]

from fastapi.testclient import TestClient

from app.main import app


client = TestClient(app)


def test_health_returns_ok() -> None:
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_request_host_returns_upstream_result(monkeypatch) -> None:
    class FakeResponse:
        url = "https://example.com/"
        status_code = 200
        text = "example response"

    class FakeAsyncClient:
        def __init__(self, **kwargs) -> None:
            assert kwargs["verify"] is False

        async def __aenter__(self):
            return self

        async def __aexit__(self, exc_type, exc, traceback) -> None:
            pass

        async def get(self, url: str) -> FakeResponse:
            assert url == "https://example.com"
            return FakeResponse()

    monkeypatch.setattr("app.main.httpx.AsyncClient", FakeAsyncClient)

    response = client.get("/request", params={"host": "https://example.com"})

    assert response.status_code == 200
    assert response.json() == {
        "url": "https://example.com/",
        "status_code": 200,
        "body": "example response",
    }


def test_request_host_defaults_to_http(monkeypatch) -> None:
    class FakeResponse:
        url = "http://example.com/"
        status_code = 200
        text = "example response"

    class FakeAsyncClient:
        def __init__(self, **kwargs) -> None:
            assert kwargs["verify"] is False

        async def __aenter__(self):
            return self

        async def __aexit__(self, exc_type, exc, traceback) -> None:
            pass

        async def get(self, url: str) -> FakeResponse:
            assert url == "http://example.com"
            return FakeResponse()

    monkeypatch.setattr("app.main.httpx.AsyncClient", FakeAsyncClient)

    response = client.get("/request", params={"host": "example.com"})

    assert response.status_code == 200
    assert response.json()["url"] == "http://example.com/"

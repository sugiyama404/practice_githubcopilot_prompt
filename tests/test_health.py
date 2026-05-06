"""GET /health エンドポイントのテストモジュール。"""

from flask.testing import FlaskClient


def test_health_get_returns_200(client: FlaskClient) -> None:
    """GET /health が HTTP 200 を返すことを検証する。"""
    response = client.get("/health")

    assert response.status_code == 200


def test_health_get_returns_status_ok(client: FlaskClient) -> None:
    """GET /health のレスポンス JSON に status: ok が含まれることを検証する。"""
    response = client.get("/health")
    data = response.get_json()

    assert data["status"] == "ok"


def test_health_get_returns_version(client: FlaskClient) -> None:
    """GET /health のレスポンス JSON に version フィールドが含まれることを検証する。"""
    response = client.get("/health")
    data = response.get_json()

    assert "version" in data

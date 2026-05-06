"""pytest フィクスチャ定義モジュール。"""

import pytest
from flask import Flask
from flask.testing import FlaskClient

from src.api.app import create_app


@pytest.fixture()
def app() -> Flask:
    """テスト用 Flask アプリケーションフィクスチャ。

    Returns:
        Flask: テストモードで設定された Flask アプリケーション。
    """
    # テスト用の設定でアプリを生成する
    flask_app = create_app()
    flask_app.config["TESTING"] = True
    return flask_app


@pytest.fixture()
def client(app: Flask) -> FlaskClient:
    """テスト用 Flask テストクライアントフィクスチャ。

    Args:
        app: テスト用 Flask アプリケーション。

    Returns:
        FlaskClient: Flask テストクライアント。
    """
    return app.test_client()

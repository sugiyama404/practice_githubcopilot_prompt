"""ルーティング定義モジュール。"""

from flask import Flask

from src.api.endpoints.health import health_bp


def register_routes(app: Flask) -> None:
    """アプリケーションに全 Blueprint を登録する。

    Args:
        app: Blueprint を登録する Flask アプリケーションインスタンス。
    """
    # health エンドポイントの Blueprint を登録する
    app.register_blueprint(health_bp)

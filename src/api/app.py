"""Flask アプリケーションのファクトリモジュール。"""

from flask import Flask

from src.api.routes import register_routes


def create_app() -> Flask:
    """Flask アプリケーションを生成するファクトリ関数。

    Returns:
        Flask: 設定済みの Flask アプリケーションインスタンス。
    """
    # Flask アプリケーションを初期化する
    app = Flask(__name__)

    # ルーティングを登録する
    register_routes(app)

    return app

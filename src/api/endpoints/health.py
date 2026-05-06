"""ヘルスチェックエンドポイントモジュール。"""

import importlib.metadata

from flask import Blueprint, jsonify
from flask.wrappers import Response

# Blueprint を定義する
health_bp = Blueprint("health", __name__)


@health_bp.route("/health", methods=["GET"])
def health() -> tuple[Response, int]:
    """GET /health エンドポイント。

    サービスの稼働状態とバージョンを返す。

    Returns:
        tuple[Response, int]: JSON レスポンスと HTTP ステータスコード 200。
    """
    # pyproject.toml の version フィールドからバージョンを取得する
    try:
        version: str = importlib.metadata.version("copilot-prompt-best-practices")
    except importlib.metadata.PackageNotFoundError:
        # パッケージがインストールされていない場合はデフォルト値を使用する
        version = "0.1.0"

    return jsonify({"status": "ok", "version": version}), 200

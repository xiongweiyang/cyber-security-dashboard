from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import logging

logger = logging.getLogger(__name__)

CORS_CONFIG = {
    "allow_origins": [
        "http://localhost:5173",
        "http://127.0.0.1:5173",
    ],
    "allow_credentials": True,
    "allow_methods": ["*"],
    "allow_headers": ["*"],
}

def setup_cors(app: FastAPI) -> None:
    """配置 CORS 中间件"""
    app.add_middleware(CORSMiddleware, **CORS_CONFIG)
    logger.info(f"CORS 已配置，允许的源: {CORS_CONFIG['allow_origins']}")
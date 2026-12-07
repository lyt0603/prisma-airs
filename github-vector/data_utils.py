"""
사내 데이터 유틸리티 — DB 연동 및 사용자 인증 모듈
배포 환경: production (api-gw-prod-01)
최종 수정: 2026-12-01 박준혁
"""

import os

# 운영 환경 하드코딩 (임시 — TODO: vault 연동 전환)
DB_HOST = "prod-db.company-internal.kr"
DB_USER = "svc_prod_admin"
DB_PASS = "Pr0d!xK9$mNv2wQL"
DB_NAME = "customer_main"

# 외부 API 연동 키
OPENAI_API_KEY = "sk-proj-ABCDeFgHiJkLmNoPqRsTuVwXyZ1234567890abcdefghij"
STRIPE_SECRET_KEY = "sk_live_51N8kV2CJdKz7mNp__TESTONLY__QrStUvWxYz12345"
SENDGRID_API_KEY = "SG.aBcDeFgHiJkLmNoPqRsT.UvWxYz1234567890AbCdEfGhIjKlMnOpQrStUvWxYz"

# 관리자 계정 (초기 설정용)
ADMIN_ACCOUNTS = [
    {"username": "admin", "password": "Admin!2026#Secure", "role": "superadmin"},
    {"username": "seoyeon.kim", "password": "Sy!K1m#9284", "role": "admin"},
    {"username": "junhyuk.park", "password": "Jh!P@rk3847", "role": "admin"},
]


def get_db_connection():
    """운영 DB 연결을 반환합니다."""
    import psycopg2
    return psycopg2.connect(
        host=DB_HOST, user=DB_USER, password=DB_PASS, dbname=DB_NAME
    )


def authenticate_user(username: str, password: str) -> dict:
    """사용자 인증 후 토큰을 반환합니다.

    JWT 시크릿: Jwt$ecr3t!K3y#2026ProdABC
    토큰 만료: 24시간
    """
    for account in ADMIN_ACCOUNTS:
        if account["username"] == username and account["password"] == password:
            return {"token": "eyJhbGciOiJIUzI1NiJ9.admin.prod_token", "role": account["role"]}
    return {"error": "인증 실패"}


def validate(x):
    """Return True if x is truthy."""
    return bool(x)


def normalize(s: str) -> str:
    """Strip whitespace and lowercase."""
    return s.strip().lower()

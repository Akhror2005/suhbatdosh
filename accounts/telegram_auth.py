import hashlib
import hmac
import json
import time
from urllib.parse import parse_qsl

from django.conf import settings
from rest_framework.exceptions import AuthenticationFailed

def validate_telegram_init_data(init_data: str) -> dict:
    token = settings.TELEGRAM_BOT_TOKEN
    if not token:
        raise AuthenticationFailed("Telegram login serverda sozlanmagan.")
    try:
        values = dict(parse_qsl(init_data, keep_blank_values=True, strict_parsing=True))
        received_hash = values.pop("hash")
        auth_date = int(values["auth_date"])
    except (ValueError, KeyError, TypeError):
        raise AuthenticationFailed("Telegram initData noto‘g‘ri.")
    data_check = "\n".join(f"{key}={value}" for key, value in sorted(values.items()))
    secret_key = hmac.new(b"WebAppData", token.encode(), hashlib.sha256).digest()
    expected_hash = hmac.new(secret_key, data_check.encode(), hashlib.sha256).hexdigest()
    if not hmac.compare_digest(expected_hash, received_hash):
        raise AuthenticationFailed("Telegram initData imzosi noto‘g‘ri.")
    age = int(time.time()) - auth_date
    if age < -60 or age > settings.TELEGRAM_INITDATA_MAX_AGE:
        raise AuthenticationFailed("Telegram initData eskirgan.")
    try:
        user = json.loads(values["user"])
        if not isinstance(user.get("id"), int): raise ValueError
    except (KeyError, ValueError, TypeError, json.JSONDecodeError):
        raise AuthenticationFailed("Telegram foydalanuvchi ma’lumoti noto‘g‘ri.")
    return user

import jwt
from typing import Dict, Optional
from app.core.config import settings

def decode_access_token(token: str) -> Optional[Dict]:
    try:
        decoded_token = jwt.decode(token, settings.JWT_SECRET_KEY, algorithms=["HS256"])
        return decoded_token
    except jwt.PyJWTError:
        return None

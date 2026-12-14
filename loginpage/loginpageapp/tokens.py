import json
import secrets
from datetime import timedelta

import jwt
import redis
from django.conf import settings
from django.utils import timezone

ACCESS_SECONDS=10
REFRESH_SECONDS=30

r = redis.Redis(host="localhost",port=6379,decode_responses=True)


def make_jwt(account_id,token_type,seconds):
    expiry=timezone.now()+timedelta(seconds=seconds)
    data={"account_id":account_id,"type":token_type,"exp":expiry}
    return jwt.encode(data,settings.SECRET_KEY,algorithm="HS256")


def decode_jwt(token,token_type):
    data=jwt.decode(token,settings.SECRET_KEY,algorithms=["HS256"])
    if data.get("type")!= token_type:
        raise jwt.InvalidTokenError("Wrong token type")
    return data


def _save(uid,account_id):
    tokens={
        "access":make_jwt(account_id,"access",ACCESS_SECONDS),
        "refresh":make_jwt(account_id,"refresh",REFRESH_SECONDS),
    }
    r.set("session:"+uid,json.dumps(tokens),ex=REFRESH_SECONDS)


def create_session(account_id):
    uid=secrets.token_urlsafe(32)
    _save(uid,account_id)
    return uid


def get_session(uid):
    value=r.get("session:"+uid) 
    if value:
        return json.loads(value)
    else:
        return None


def refresh_session(uid):
    session=get_session(uid)
    if session is None:
        return False
    try:
        data=decode_jwt(session["refresh"],"refresh")   
    except jwt.PyJWTError:
        delete_session(uid)
        return False
    _save(uid,data["account_id"])
    return True


def delete_session(uid):
    r.delete("session:"+uid)
from functools import wraps
from flask import current_app, request, jsonify, g
from itsdangerous import URLSafeTimedSerializer, BadSignature
from models import User
from extensions import db


def _serializer():
    return URLSafeTimedSerializer(current_app.config['SECRET_KEY'])


# The frontend is on another domain, so it sends a signed token instead of a session cookie
def make_token(user):
    return _serializer().dumps(user.id)


def login_required(fn):
    @wraps(fn)
    def wrapper(*args, **kwargs):
        token = request.headers.get('Authorization', '').removeprefix('Bearer ').strip()
        try:
            user_id = _serializer().loads(token, max_age=60 * 60 * 24 * 7)
        except BadSignature:
            return jsonify({"success": False, "error": "Please login again"}), 401
        g.user = db.session.get(User, user_id)
        if not g.user:
            return jsonify({"success": False, "error": "Please login again"}), 401
        return fn(*args, **kwargs)
    return wrapper

from flask import Blueprint, request, jsonify, g, render_template, make_response, current_app
from app import db
from app.models import User
from app.utils import create_access_token, decode_token

bp = Blueprint('auth', __name__)


@bp.route('/api/login', methods=['POST'])
def login():
    data = request.get_json() or {}
    login = data.get('login')
    password = data.get('password')
    if not login or not password:
        return jsonify({'error': 'Missing credentials'}), 400
    user = User.query.filter_by(login=login).first()
    if not user:
        current_app.logger.info('Login failed: user not found: %s', login)
        return jsonify({'error': 'Invalid credentials'}), 401
    
    try:
        ok = user.check_password(password)
    except Exception as e:
        current_app.logger.exception('Error checking password for %s: %s', login, e)
        ok = False
    if not ok:
        current_app.logger.info('Login failed: bad password for %s', login)
        return jsonify({'error': 'Invalid credentials'}), 401
    token = create_access_token(user.id, user.role)
    
    user.last_login = db.func.now()
    try:
        db.session.commit()
    except Exception:
        db.session.rollback()
    current_app.logger.info('Login success: %s (role=%s)', user.login, user.role)
    resp = make_response(jsonify({'access_token': token, 'user': user.to_dict()}))
    
    max_age = current_app.config.get('JWT_EXP_DELTA_SECONDS', 3600)
    resp.set_cookie('access_token', token, max_age=max_age, httponly=True)
    return resp


@bp.route('/login')
def login_page():
    return render_template('login.html')


@bp.route('/api/logout', methods=['POST'])
def logout():
    resp = make_response(jsonify({'message': 'logged out'}))
    resp.set_cookie('access_token', '', expires=0)
    return resp


@bp.route('/api/me')
def me():
    auth = request.headers.get('Authorization', None)
    token = None
    if auth and auth.startswith('Bearer '):
        token = auth.split(' ', 1)[1]
    else:
        token = request.cookies.get('access_token')
    if not token:
        return jsonify({'error': 'Missing token'}), 401
    payload = decode_token(token)
    if not payload:
        return jsonify({'error': 'Invalid or expired token'}), 401
    sub = payload.get('sub')
    try:
        user_key = int(sub)
    except Exception:
        user_key = sub
    user = User.query.get(user_key)
    if not user:
        return jsonify({'error': 'User not found'}), 401
    return jsonify(user.to_dict())

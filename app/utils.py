from flask import request, current_app, jsonify, g
import jwt
from datetime import datetime, timedelta
from functools import wraps
from app.models import User, Employee, Office, Department, Branch


def get_pagination_params(default_page=1, default_per_page=25):
    try:
        page = int(request.args.get('page', default_page))
        per_page = int(request.args.get('per_page', default_per_page))
    except ValueError:
        page, per_page = default_page, default_per_page
    return page, per_page


def create_access_token(user_id, role, expires_delta=None):
    if expires_delta is None:
        expires_delta = timedelta(seconds=current_app.config.get('JWT_EXP_DELTA_SECONDS', 3600))
    now = datetime.utcnow()
    # JWT subject should be a string per JWT recommendations and some libraries' checks
    payload = {
        'sub': str(user_id),
        'role': role,
        'iat': now,
        'exp': now + expires_delta
    }
    token = jwt.encode(payload, current_app.config['SECRET_KEY'], algorithm='HS256')
    # PyJWT returns str in newer versions, bytes in older; ensure str
    if isinstance(token, bytes):
        token = token.decode('utf-8')
    return token


def decode_token(token):
    try:
        payload = jwt.decode(token, current_app.config['SECRET_KEY'], algorithms=['HS256'])
        return payload
    except jwt.ExpiredSignatureError:
        current_app.logger.info('Token expired')
        return None
    except jwt.InvalidTokenError as e:
        current_app.logger.info('Invalid token: %s', e)
        return None
    except Exception as e:
        current_app.logger.exception('Unexpected error decoding token: %s', e)
        return None


def jwt_required(roles=None):
    def decorator(f):
        @wraps(f)
        def decorated(*args, **kwargs):
            auth = request.headers.get('Authorization', None)
            token = None
            if auth and auth.startswith('Bearer '):
                token = auth.split(' ', 1)[1]
            else:
                # allow token from cookie for browser-based requests
                token = request.cookies.get('access_token')
                if not token:
                    return jsonify({'error': 'Missing authorization token'}), 401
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
            if roles and user.role not in roles:
                return jsonify({'error': 'Forbidden'}), 403
            g.current_user = user
            return f(*args, **kwargs)
        return decorated
    return decorator


def can_manage_employee(user, target_employee_id=None, office_id=None):
    # Admins can manage everyone
    if not user:
        return False
    if user.role == 'ADMIN':
        return True

    # Chiefs can manage employees that are in branches or departments they lead
    if user.role != 'CHIEF':
        return False

    # find branches and departments where this user is chief
    branch_ids = [b.id for b in Branch.query.filter_by(chief_id=user.employee_id).all()]
    dept_ids = [d.id for d in Department.query.filter_by(chief_id=user.employee_id).all()]

    if office_id is not None:
        office = Office.query.get(office_id)
        if not office:
            return False
        if office.department_id in dept_ids:
            return True
        # check branch
        if office.department and office.department.branch and office.department.branch.id in branch_ids:
            return True
        return False

    if target_employee_id is not None:
        target = Employee.query.get(target_employee_id)
        if not target or not target.office:
            return False
        dept_id = target.office.department_id
        if dept_id in dept_ids:
            return True
        if target.office.department and target.office.department.branch and target.office.department.branch.id in branch_ids:
            return True
        return False

    return False
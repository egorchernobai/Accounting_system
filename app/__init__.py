from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from config import Config
from flask import request, redirect, url_for, jsonify

db = SQLAlchemy()
migrate = Migrate()

def create_app(config_class=Config):
    app = Flask(__name__)
    app.config.from_object(config_class)

    db.init_app(app)
    migrate.init_app(app, db)

    from app.routes import employee, branch, rom, power_unit, motherboard, gpu, fan, pc, departament, office, ram, assemble, cpu, cooler, main, auth

    app.register_blueprint(assemble.bp)
    app.register_blueprint(assemble.bp2)
    app.register_blueprint(employee.bp)
    app.register_blueprint(branch.bp)
    app.register_blueprint(departament.bp)
    app.register_blueprint(office.bp)
    app.register_blueprint(ram.bp)
    app.register_blueprint(cpu.bp)
    app.register_blueprint(cooler.bp)
    app.register_blueprint(pc.bp)
    app.register_blueprint(main.bp)
    app.register_blueprint(fan.bp)
    app.register_blueprint(gpu.bp)
    app.register_blueprint(motherboard.bp)
    app.register_blueprint(power_unit.bp)
    app.register_blueprint(rom.bp)
    app.register_blueprint(auth.bp)
    
    from app.utils import decode_token
    from app.models import User
    @app.before_request
    def require_login_and_authorize():
        path = request.path
        if path.startswith('/static') or path.startswith('/favicon'):
            return None
        allow_paths = ['/login', '/api/login', '/api/logout', '/api/me']
        if path in allow_paths:
            return None


        auth = request.headers.get('Authorization', None)
        token = None
        if auth and auth.startswith('Bearer '):
            token = auth.split(' ', 1)[1]
        else:
            token = request.cookies.get('access_token')

        if not token:
            if path.startswith('/api'):
                return jsonify({'error': 'Missing token'}), 401
            return redirect(url_for('auth.login_page'))

        payload = decode_token(token)
        if not payload:
            if path.startswith('/api'):
                return jsonify({'error': 'Invalid or expired token'}), 401
            return redirect(url_for('auth.login_page'))

        sub = payload.get('sub')
        try:
            user_key = int(sub)
        except Exception:
            user_key = sub
        user = User.query.get(user_key)
        if not user:
            if path.startswith('/api'):
                return jsonify({'error': 'User not found'}), 401
            return redirect(url_for('auth.login_page'))

        
        if user.role == 'CHIEF':

            if path == '/' or path.startswith('/employee'):
                if path == '/':
                    return redirect(url_for('employee.employees_page'))
                return None

            allowed_api_prefixes = (
                '/api/employees',
                '/api/branches',
                '/api/departments',
                '/api/offices',
                '/api/office',
                '/api/branch',
                '/api/department'
            )
            if any(path.startswith(p) for p in allowed_api_prefixes):
                return None


            if path.startswith('/api'):
                return jsonify({'error': 'Forbidden for chief'}), 403
            return redirect(url_for('employee.employees_page'))

        return None
    
    
    for rule in app.url_map.iter_rules():
        print(rule)
    return app

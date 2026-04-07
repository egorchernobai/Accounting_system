from flask import Blueprint, request, jsonify
from app import db
from app.models import Department

bp = Blueprint('department', __name__, url_prefix='/api/departments')

@bp.route('/', methods=['GET'])
def get_departments():
    branch_id = request.args.get('branch_id', type=int)
    query = Department.query
    if branch_id:
        query = query.filter_by(branch_id=branch_id)
    depts = query.all()
    return jsonify([{"id": d.id, "name": d.name, "branch_id": d.branch_id} for d in depts])

@bp.route('/', methods=['POST'])
def create_department():
    data = request.get_json()
    d = Department(name=data['name'], branch_id=data['branch_id'], chief_id=data.get('chief_id'))
    db.session.add(d)
    db.session.commit()
    return jsonify({"id": d.id, "name": d.name, "branch_id": d.branch_id, "chief_id": d.chief_id}), 201

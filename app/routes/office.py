from flask import Blueprint, request, jsonify
from app import db
from app.models import Office

bp = Blueprint('office', __name__, url_prefix='/api/offices')

@bp.route('/', methods=['GET'])
def get_offices():
    department_id = request.args.get('department_id', type=int)
    query = Office.query
    if department_id:
        query = query.filter_by(department_id=department_id)
    offices = query.all()
    return jsonify([{"id": o.id, "number": o.number, "department_id": o.department_id} for o in offices])

@bp.route('/', methods=['POST'])
def create_office():
    data = request.get_json()
    o = Office(number=data['number'], department_id=data['department_id'])
    db.session.add(o)
    db.session.commit()
    return jsonify({"id": o.id, "number": o.number, "department_id": o.department_id}), 201

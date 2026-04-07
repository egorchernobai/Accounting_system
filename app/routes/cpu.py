from flask import Blueprint, request, jsonify
from app import db
from app.models import CPU

bp = Blueprint('cpu', __name__, url_prefix='/api/cpu')
    
@bp.route('/', methods=['GET'])
def get_cpus():
    cpus = CPU.query.all()
    return jsonify([{"id": c.id, "assemble_id": c.assemble_id, "manufacturer": c.manufacturer, "model": c.model} for c in cpus])

@bp.route('/', methods=['POST'])
def create_cpu():
    data = request.get_json()
    c = CPU(**data)
    db.session.add(c)
    db.session.commit()
    return jsonify({"id": c.id, "assemble_id": c.assemble_id, "manufacturer": c.manufacturer, "model": c.model}), 201

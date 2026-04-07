from flask import Blueprint, request, jsonify
from app import db
from app.models import RAM

bp = Blueprint('ram', __name__, url_prefix='/api/ram')

@bp.route('/', methods=['GET'])
def get_rams():
    rams = RAM.query.all()
    return jsonify([{"id": r.id, "assemble_id": r.assemble_id, "manufacturer": r.manufacturer, "model": r.model, "capacity_gb": r.capacity_gb, "type_ddr": r.type_ddr, "memory_type": r.memory_type, "sticks_count": r.sticks_count} for r in rams])

@bp.route('/', methods=['POST'])
def create_ram():
    data = request.get_json()
    r = RAM(**data)
    db.session.add(r)
    db.session.commit()
    return jsonify({"id": r.id, "assemble_id": r.assemble_id, "manufacturer": r.manufacturer, "model": r.model, "capacity_gb": r.capacity_gb, "type_ddr": r.type_ddr, "memory_type": r.memory_type, "sticks_count": r.sticks_count}), 201

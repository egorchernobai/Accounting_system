from flask import Blueprint, request, jsonify
from app import db
from app.models import ROM

bp = Blueprint('ROM', __name__, url_prefix='/api/rom')

@bp.route('/', methods=['GET'])
def get_rams():
    rams = ROM.query.all()
    return jsonify([{"id": r.id, "assemble_id": r.assemble_id, "manufacturer": r.manufacturer, "model": r.model, "capacity_gb": r.capacity_gb, "type_rom": r.type_rom} for r in rams])

@bp.route('/', methods=['POST'])
def create_ram():
    data = request.get_json()
    r = ROM(**data)
    db.session.add(r)
    db.session.commit()
    return jsonify({"id": r.id, "assemble_id": r.assemble_id, "manufacturer": r.manufacturer, "model": r.model, "capacity_gb": r.capacity_gb, "type_rom": r.type_rom}), 201

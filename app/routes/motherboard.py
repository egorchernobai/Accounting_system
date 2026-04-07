from flask import Blueprint, request, jsonify
from app import db
from app.models import Motherboard

bp = Blueprint('Motherboard', __name__, url_prefix='/api/motherboard')

@bp.route('/', methods=['GET'])
def get_gpu():
    motherboards = Motherboard.query.all()
    return jsonify([{"id": m.id, "assemble_id": m.assemble_id, "manufacturer": m.manufacturer, "model": m.model, "socket": m.socket, "pci_e_count": m.pci_e_count, "supported_ram_type": m.supported_ram_type} for m in motherboards])

@bp.route('/', methods=['POST'])
def create_fan():
    data = request.get_json()
    m = Motherboard(**data)
    db.session.add(m)
    db.session.commit()
    return jsonify({"id": m.id, "assemble_id": m.assemble_id, "manufacturer": m.manufacturer, "model": m.model, "socket": m.socket, "pci_e_count": m.pci_e_count, "supported_ram_type": m.supported_ram_type}), 201

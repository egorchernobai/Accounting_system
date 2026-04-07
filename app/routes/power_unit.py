from flask import Blueprint, request, jsonify
from app import db
from app.models import PowerUnit

bp = Blueprint('PowerUnit', __name__, url_prefix='/api/power_unit')

@bp.route('/', methods=['GET'])
def get_fans():
    powerunits = PowerUnit.query.all()
    return jsonify([{"id": p.id, "assemble_id": p.assemble_id, "manufacturer": p.manufacturer, "model": p.model, "power_W": p.power_w} for p in powerunits])

@bp.route('/', methods=['POST'])
def create_fan():
    data = request.get_json()
    p = PowerUnit(**data)
    db.session.add(p)
    db.session.commit()
    return jsonify({"id": p.id, "assemble_id": p.assemble_id, "manufacturer": p.manufacturer, "model": p.model, "power_W": p.power_w}), 201

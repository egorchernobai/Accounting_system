from flask import Blueprint, request, jsonify
from app import db
from app.models import Fan

bp = Blueprint('Fan', __name__, url_prefix='/api/fan')

@bp.route('/', methods=['GET'])
def get_fans():
    fans = Fan.query.all()
    return jsonify([{"id": f.id, "assemble_id": f.assemble_id, "manufacturer": f.manufacturer, "model": f.model, "quantity": f.quantity} for f in fans])

@bp.route('/', methods=['POST'])
def create_fan():
    data = request.get_json()
    f = Fan(**data)
    db.session.add(f)
    db.session.commit()
    return jsonify({"id": f.id, "assemble_id": f.assemble_id, "manufacturer": f.manufacturer, "model": f.model, "quantity": f.quantity}), 201

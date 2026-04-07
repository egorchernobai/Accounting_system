from flask import Blueprint, request, jsonify
from app import db
from app.models import Cooler

bp = Blueprint('Cooler', __name__, url_prefix='/api/cooler')

@bp.route('/', methods=['GET'])
def get_items():
    items = Cooler.query.all()
    return jsonify([{"id": i.id, "assemble_id": i.assemble_id, "manufacturer": i.manufacturer, "model": i.model, "cooler_type": i.cooler_type} for i in items])

@bp.route('/', methods=['POST'])
def create_item():
    data = request.get_json()
    item = Cooler(**data)
    db.session.add(item)
    db.session.commit()
    return jsonify({"id": item.id, "assemble_id": item.assemble_id, "manufacturer": item.manufacturer, "model": item.model, "cooler_type": item.cooler_type}), 201

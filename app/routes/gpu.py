from flask import Blueprint, request, jsonify
from app import db
from app.models import GPU

bp = Blueprint('GPU', __name__, url_prefix='/api/gpu')

@bp.route('/', methods=['GET'])
def get_gpu():
    gpus = GPU.query.all()
    return jsonify([{"id": g.id, "assemble_id": g.assemble_id, "manufacturer": g.manufacturer, "model": g.model, "vram_mb": g.vram_mb} for g in gpus])

@bp.route('/', methods=['POST'])
def create_fan():
    data = request.get_json()
    g = GPU(**data)
    db.session.add(g)
    db.session.commit()
    return jsonify({"id": g.id, "assemble_id": g.assemble_id, "manufacturer": g.manufacturer, "model": g.model, "vram_mb": g.vram_mb}), 201

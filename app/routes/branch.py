from flask import Blueprint, request, jsonify, render_template
from app import db
from app.models import Branch

bp = Blueprint('branch', __name__, url_prefix='/api/branches')

@bp.route('/', methods=['GET'])
def get_branches():
    branches = Branch.query.all()
    return jsonify([{"id": b.id, "name": b.name} for b in branches])

@bp.route('/', methods=['POST'])
def create_branch():
    data = request.get_json()
    b = Branch(name=data['name'], address=data.get('address'), chief_id=data.get('chief_id'))
    db.session.add(b)
    db.session.commit()
    return jsonify({"id": b.id, "name": b.name, "address": b.address, "chief_id": b.chief_id}), 201

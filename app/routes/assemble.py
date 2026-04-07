from flask import Blueprint, request, jsonify, render_template
from app import db
from app.models import Assemble, CPU, RAM, GPU, Cooler, Fan, Motherboard, PowerUnit, ROM

bp = Blueprint('assemble', __name__, url_prefix='/api/assemble')

bp2 = Blueprint('assemble_page', __name__)
@bp2.route('/add_assemble')
def add_pc_page():
    return render_template('add_assemble.html')

@bp.route('/', methods=['GET'])
def get_assembles():
    assembles = Assemble.query.all()
    result = []
    for a in assembles:
        result.append({
            "id": a.id,
            "company": a.company,
            "cdrom": a.cdrom
        })
    return jsonify(result)

@bp.route('/', methods=['POST'])
def create_assemble():
    data = request.get_json()
    assemble = Assemble(company='Сборка из существующих компонентов')
    db.session.add(assemble)
    db.session.flush()
    cpu = CPU.query.get(data['cpu_id'])
    if cpu: cpu.assemble_id = assemble.id

    mb = Motherboard.query.get(data['motherboard_id'])
    if mb: mb.assemble_id = assemble.id

    ram = RAM.query.get(data['ram_id'])
    if ram: ram.assemble_id = assemble.id

    gpu = GPU.query.get(data['gpu_id'])
    if gpu: gpu.assemble_id = assemble.id

    rom = ROM.query.get(data['rom_id'])
    if rom: rom.assemble_id = assemble.id

    pu = PowerUnit.query.get(data['power_unit_id'])
    if pu: pu.assemble_id = assemble.id

    cooler = Cooler.query.get(data['cooler_id'])
    if cooler: cooler.assemble_id = assemble.id

    fan = Fan.query.get(data['fan_id'])
    if fan: fan.assemble_id = assemble.id

    db.session.commit()
    return jsonify({"id": assemble.id}), 201

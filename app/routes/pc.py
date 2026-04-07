from flask import Blueprint, request, jsonify, render_template
from app import db
from app.models import PC, Assemble,Employee, Office, OldPC

bp = Blueprint('pc', __name__)

@bp.route('/api/pc', methods=['GET'])
def get_():
    pcs = PC.query.all()
    return jsonify([{"id": p.id, "assemble_id": p.assemble_id, "employee_id": p.employee_id, "office_id": p.office_id, "assemble_id": p.assemble_id, "purchase_date": p.purchase_date, "price": p.price, "serial_number": p.serial_number} for p in pcs])

@bp.route('/api/pc', methods=['POST'])
def create_pc():
    data = request.get_json()

    pc = PC(
        assemble_id=data['assemble_id'],
        employee_id=data.get('employee_id') or None,
        office_id=data.get('office_id') or None,
        purchase_date=data.get('purchase_date'),
        price=data.get('price'),
        serial_number=data.get('serial_number')
    )

    db.session.add(pc)
    db.session.commit()

    return jsonify({'id': pc.id}), 201


@bp.route('/pcs')
def old_pcs_page():
    return render_template('pc.html')

@bp.route('/pcs/create')
def pcs_create_page():
    
    return render_template('pc_create.html', assemblies = Assemble.query.all(), employees=Employee.query.all(), offices=Office.query.all())

@bp.route('/api/pcs', methods=['GET'])
def get_pcs():
    pcs = PC.query.join(Employee).join(Office).all()
    result = []
    for pc in pcs:
        result.append({
            "id": pc.id,
            "employee_name": pc.employee.fcs if pc.employee else "",
            "office_number": pc.office.number if pc.office else "",
            "assemble_id": pc.assemble_id,
            "purchase_date": str(pc.purchase_date),
            "price": pc.price,
            "serial_number": pc.serial_number
        })
    return jsonify(result)

@bp.route('/api/old_pcs', methods=['GET'])
def get_old_pcs():
    old_pcs = (
        db.session.query(OldPC, Employee, Office)
        .join(Employee, Employee.id == OldPC.employee_id)
        .join(Office, Office.id == OldPC.office_id)
        .all()
    )

    result = []
    for pc, emp, office in old_pcs:
        result.append({
            "id": pc.pc_id,
            "employee_name": emp.fcs if emp else "",
            "office_number": office.number if office else "",
            "assemble_id": pc.assemble_id,
            "purchase_date": str(pc.purchase_date),
            "price": pc.price,
            "serial_number": pc.serial_number
        })

    return jsonify(result)

@bp.route('/api/pcs/<int:pc_id>', methods=['DELETE'])
def delete_pc(pc_id):
    pc = PC.query.get_or_404(pc_id)
    db.session.delete(pc)
    db.session.commit()
    return jsonify({"message": "Компьютер удален"}), 200

@bp.route('/pcs/<int:pc_id>/replace')
def replace_pc_page(pc_id):
    pc = PC.query.get_or_404(pc_id)

    return render_template(
        'pc_replace.html',
        pc=pc,
        assemblies=Assemble.query.all(),
        employee=pc.employee,
        office=pc.office
    )

@bp.route('/pcs/<int:pc_id>/replace', methods=['POST'])
def replace_pc(pc_id):
    pc = PC.query.get_or_404(pc_id)
    
    old_assemble_id = pc.assemble_id
    old_serial_number = pc.serial_number

    data = request.form 
    pc.assemble_id = int(data['assemble_id'])
    pc.purchase_date = data.get('purchase_date')
    pc.serial_number = data.get('serial_number')

    db.session.commit()

    old_assembly = Assemble.query.get(old_assemble_id)
    new_assembly = Assemble.query.get(pc.assemble_id)

    return render_template(
        'pc_replace_report.html',
        pc=pc,
        employee=pc.employee,
        office=pc.office,
        old_assembly=old_assembly,
        new_assembly=new_assembly,
        old_serial_number=old_serial_number
    )

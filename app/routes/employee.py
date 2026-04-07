from flask import Blueprint, render_template, request, jsonify, g
from app import db
from app.models import Employee, Office, Department, Branch
from app.utils import jwt_required, can_manage_employee

bp = Blueprint('employee', __name__)

@bp.route('/employee')
def employees_page():
    return render_template('employee.html')

@bp.route('/api/employees', methods=['GET'])
def get_employees():
    branch_id = request.args.get('branch_id', type=int)
    department_id = request.args.get('department_id', type=int)
    office_id = request.args.get('office_id', type=int)

    query = Employee.query.join(Office).join(Department).join(Branch)

    if branch_id:
        query = query.filter(Branch.id == branch_id)
    if department_id:
        query = query.filter(Department.id == department_id)
    if office_id:
        query = query.filter(Office.id == office_id)

    employees = query.all()
    return jsonify([{
        "id": e.id,
        "fcs": e.fcs,
        "post": e.post,
        "office_id": e.office_id,
        "office_number": e.office.number,
        "department_id": e.office.department.id,
        "department_name": e.office.department.name,
        "branch_id": e.office.department.branch.id,
        "branch_name": e.office.department.branch.name
    } for e in employees])

@bp.route('/api/employees', methods=['POST'])
@jwt_required()
def add_employee():
    data = request.get_json()
    office_id = data.get('office_id')
    
    if g.current_user.role == 'chief' and not can_manage_employee(g.current_user, office_id=office_id):
        return jsonify({'error': 'Forbidden'}), 403
    e = Employee(fcs=data['fcs'], post=data['post'], office_id=office_id)
    db.session.add(e)
    db.session.commit()
    return jsonify({"id": e.id, "fcs": e.fcs, "post": e.post, "office_id": e.office_id}), 201

@bp.route('/api/employees/<int:employee_id>', methods=['DELETE'])
@jwt_required()
def delete_employee(employee_id):
    
    if g.current_user.role == 'chief' and not can_manage_employee(g.current_user, target_employee_id=employee_id):
        return jsonify({'error': 'Forbidden'}), 403
    employee = Employee.query.get_or_404(employee_id)
    db.session.delete(employee)
    db.session.commit()
    return jsonify({"message": f"Сотрудник {employee.fcs} удалён"}), 200
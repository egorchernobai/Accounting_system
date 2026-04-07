from marshmallow_sqlalchemy import SQLAlchemyAutoSchema
from app.models import PC, Employee, Assemble, Branch, Department, Office
from app import db


class PCSchema(SQLAlchemyAutoSchema):
    class Meta:
        model = PC
        include_fk = True
        load_instance = True


class EmployeeSchema(SQLAlchemyAutoSchema):
    class Meta:
        model = Employee
        include_fk = True
        load_instance = True


class AssembleSchema(SQLAlchemyAutoSchema):
    class Meta:
        model = Assemble
        include_fk = True
        load_instance = True


class BranchSchema(SQLAlchemyAutoSchema):
    class Meta:
        model = Branch
        include_fk = True
        load_instance = True


class DepartmentSchema(SQLAlchemyAutoSchema):
    class Meta:
        model = Department
        include_fk = True
        load_instance = True


class OfficeSchema(SQLAlchemyAutoSchema):
    class Meta:
        model = Office
        include_fk = True
        load_instance = True
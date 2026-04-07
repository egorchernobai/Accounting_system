from app import db
from werkzeug.security import generate_password_hash, check_password_hash

# set schema name in __table_args__

class Assemble(db.Model):
    __tablename__ = 'assemble'
    __table_args__ = {'schema': 'chernobay_es'}

    id = db.Column(db.Integer, primary_key=True)
    company = db.Column(db.String(255))
    cdrom = db.Column(db.Boolean, default=False)

    # relationships
    cooler = db.relationship('Cooler', backref='assemble', cascade='all, delete-orphan', lazy='joined')
    cpu = db.relationship('CPU', backref='assemble', cascade='all, delete-orphan', lazy='joined')
    fan = db.relationship('Fan', backref='assemble', cascade='all, delete-orphan', lazy='joined')
    gpu = db.relationship('GPU', backref='assemble', cascade='all, delete-orphan', lazy='joined')
    motherboard = db.relationship('Motherboard', backref='assemble', cascade='all, delete-orphan', lazy='joined')
    power_unit = db.relationship('PowerUnit', backref='assemble', cascade='all, delete-orphan', lazy='joined')
    ram = db.relationship('RAM', backref='assemble', cascade='all, delete-orphan', lazy='joined')
    rom = db.relationship('ROM', backref='assemble', cascade='all, delete-orphan', lazy='joined')


class Cooler(db.Model):
    __tablename__ = 'cooler'
    __table_args__ = {'schema': 'chernobay_es'}

    id = db.Column(db.Integer, primary_key=True)
    assemble_id = db.Column(db.Integer, db.ForeignKey('chernobay_es.assemble.id', ondelete='CASCADE'), nullable=False)
    manufacturer = db.Column(db.String(200))
    model = db.Column(db.String(200))
    cooler_type = db.Column(db.String(50))


class CPU(db.Model):
    __tablename__ = 'cpu'
    __table_args__ = {'schema': 'chernobay_es'}

    id = db.Column(db.Integer, primary_key=True)
    assemble_id = db.Column(db.Integer, db.ForeignKey('chernobay_es.assemble.id', ondelete='CASCADE'), nullable=False)
    manufacturer = db.Column(db.String(200))
    model = db.Column(db.String(200))
    cores = db.Column(db.Integer)
    threads = db.Column(db.Integer)
    socket = db.Column(db.String(50))
    frequency_ghz = db.Column(db.Float)
    supported_ram = db.Column(db.String(100))
    has_integrated_gpu = db.Column(db.Boolean)


class Department(db.Model):
    __tablename__ = 'department'
    __table_args__ = {'schema': 'chernobay_es'}

    id = db.Column(db.Integer, primary_key=True)
    branch_id = db.Column(db.Integer, db.ForeignKey('chernobay_es.branch.id', ondelete='CASCADE'), nullable=False)
    name = db.Column(db.String(255), nullable=False)
    chief_id = db.Column(db.Integer, db.ForeignKey('chernobay_es.employee.id', ondelete='SET NULL'))

    branch = db.relationship('Branch', backref=db.backref('departments', lazy='dynamic'))


class Branch(db.Model):
    __tablename__ = 'branch'
    __table_args__ = {'schema': 'chernobay_es'}

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(255), nullable=False)
    address = db.Column(db.Text)
    chief_id = db.Column(db.Integer, db.ForeignKey('chernobay_es.employee.id', ondelete='SET NULL'))


class Employee(db.Model):
    __tablename__ = 'employee'
    __table_args__ = {'schema': 'chernobay_es'}

    id = db.Column(db.Integer, primary_key=True)
    office_id = db.Column(db.Integer, db.ForeignKey('chernobay_es.office.id', ondelete='SET NULL'))
    fcs = db.Column(db.String(300), nullable=False)
    post = db.Column(db.String(200))

    office = db.relationship('Office', backref=db.backref('employees', lazy='dynamic'))


class Fan(db.Model):
    __tablename__ = 'fan'
    __table_args__ = {'schema': 'chernobay_es'}

    id = db.Column(db.Integer, primary_key=True)
    assemble_id = db.Column(db.Integer, db.ForeignKey('chernobay_es.assemble.id', ondelete='CASCADE'), nullable=False)
    manufacturer = db.Column(db.String(200))
    model = db.Column(db.String(200))
    quantity = db.Column(db.Integer)


class GPU(db.Model):
    __tablename__ = 'gpu'
    __table_args__ = {'schema': 'chernobay_es'}

    id = db.Column(db.Integer, primary_key=True)
    assemble_id = db.Column(db.Integer, db.ForeignKey('chernobay_es.assemble.id', ondelete='CASCADE'), nullable=False)
    manufacturer = db.Column(db.String(200))
    model = db.Column(db.String(200))
    vram_mb = db.Column(db.Integer)


class Motherboard(db.Model):
    __tablename__ = 'motherboard'
    __table_args__ = {'schema': 'chernobay_es'}

    id = db.Column(db.Integer, primary_key=True)
    assemble_id = db.Column(db.Integer, db.ForeignKey('chernobay_es.assemble.id', ondelete='CASCADE'), nullable=False)
    manufacturer = db.Column(db.String(200))
    model = db.Column(db.String(200))
    socket = db.Column(db.String(50))
    pci_e_count = db.Column(db.Integer)
    supported_ram_type = db.Column(db.String(20))


class Office(db.Model):
    __tablename__ = 'office'
    __table_args__ = {'schema': 'chernobay_es'}

    id = db.Column(db.Integer, primary_key=True)
    number = db.Column('number', db.String(50))
    department_id = db.Column(db.Integer, db.ForeignKey('chernobay_es.department.id', ondelete='CASCADE'), nullable=False)

    department = db.relationship('Department', backref=db.backref('offices', lazy='dynamic'))


class PC(db.Model):
    __tablename__ = 'pc'
    __table_args__ = {'schema': 'chernobay_es'}

    id = db.Column(db.Integer, primary_key=True)
    employee_id = db.Column(db.Integer, db.ForeignKey('chernobay_es.employee.id', ondelete='RESTRICT'), nullable=False)
    office_id = db.Column(db.Integer, db.ForeignKey('chernobay_es.office.id', ondelete='RESTRICT'), nullable=False)
    assemble_id = db.Column(db.Integer, db.ForeignKey('chernobay_es.assemble.id', ondelete='SET NULL'))
    purchase_date = db.Column(db.Date)
    price = db.Column(db.Integer)
    serial_number = db.Column(db.String(100))

    employee = db.relationship('Employee', backref=db.backref('pcs', lazy='dynamic'))
    office = db.relationship('Office', backref=db.backref('pcs', lazy='dynamic'))
    assemble = db.relationship('Assemble', backref=db.backref('pcs', lazy='dynamic'))


class PowerUnit(db.Model):
    __tablename__ = 'power_unit'
    __table_args__ = {'schema': 'chernobay_es'}

    id = db.Column(db.Integer, primary_key=True)
    assemble_id = db.Column(db.Integer, db.ForeignKey('chernobay_es.assemble.id', ondelete='CASCADE'), nullable=False)
    manufacturer = db.Column(db.String(200))
    model = db.Column(db.String(200))
    power_w = db.Column(db.Integer)


class RAM(db.Model):
    __tablename__ = 'ram'
    __table_args__ = {'schema': 'chernobay_es'}

    id = db.Column(db.Integer, primary_key=True)
    assemble_id = db.Column(db.Integer, db.ForeignKey('chernobay_es.assemble.id', ondelete='CASCADE'), nullable=False)
    manufacturer = db.Column(db.String(200))
    model = db.Column(db.String(200))
    capacity_gb = db.Column(db.Integer)
    type_ddr = db.Column(db.String(10))
    memory_type = db.Column(db.String(50))
    sticks_count = db.Column(db.Integer)


class ROM(db.Model):
    __tablename__ = 'rom'
    __table_args__ = {'schema': 'chernobay_es'}

    id = db.Column(db.Integer, primary_key=True)
    assemble_id = db.Column(db.Integer, db.ForeignKey('chernobay_es.assemble.id', ondelete='CASCADE'), nullable=False)
    manufacturer = db.Column(db.String(200))
    model = db.Column(db.String(200))
    capacity_gb = db.Column(db.Integer)
    type_rom = db.Column(db.String(20))

class User(db.Model):
    __tablename__ = 'users'
    __table_args__ = {'schema': 'chernobay_es'}

    id = db.Column(db.Integer, primary_key=True)
    login = db.Column(db.String(100), unique=True, nullable=False)
    password_hash = db.Column(db.Text, nullable=False)
    role = db.Column(db.String(20), nullable=False)
    employee_id = db.Column(db.Integer, db.ForeignKey('chernobay_es.employee.id', ondelete='SET NULL'))
    created_at = db.Column(db.DateTime, server_default=db.func.now())
    last_login = db.Column(db.DateTime)

    def set_password(self, password):
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        try:
            return check_password_hash(self.password_hash, password)
        except ValueError:
            # fallback for legacy/plaintext hashes: if stored value equals the clear password,
            # accept and upgrade to a secure hash
            if self.password_hash is None:
                return False
            if self.password_hash == password:
                try:
                    self.set_password(password)
                    db.session.add(self)
                    db.session.commit()
                except Exception:
                    db.session.rollback()
                return True
            return False

    def to_dict(self):
        return {"id": self.id, "login": self.login, "role": self.role, "employee_id": self.employee_id}

class OldPC(db.Model):
    __tablename__ = 'old_pcs'
    __table_args__ = {'schema': 'chernobay_es'}

    pc_id = db.Column(db.Integer, primary_key=True)
    employee_id = db.Column(db.Integer)
    office_id = db.Column(db.Integer)
    assemble_id = db.Column(db.Integer)
    purchase_date = db.Column(db.Date)
    price = db.Column(db.Numeric)
    serial_number = db.Column(db.String)
"""
PHẦN 1: BÁO CÁO LỖI CẤU HÌNH

1. Lỗi ở quan hệ 1-1 (Nhân viên <-> Thiết bị)
- Tên lỗi: Không thiết lập ràng buộc đối tượng đơn (Scalar) cho quan hệ 1-1.
- Vị trí dòng code gây lỗi: device = relationship("Device", back_populates="employee") (trong class Employee)
- Nguyên nhân gây lỗi: Mặc định relationship tạo ra quan hệ 1-N (trả về danh sách). Để đảm bảo 1 nhân viên chỉ được cấp 1 thiết bị, bắt buộc phải ép cấu hình trả về một đối tượng duy nhất.
- Cách khắc phục: Thêm tham số uselist=False vào cấu hình relationship.
  Sửa thành: device = relationship("Device", back_populates="employee", uselist=False)

2. Lỗi ở quan hệ 1-N (Phòng ban <-> Nhân viên)
- Tên lỗi: Lỗi đồng bộ ngược back_populates trỏ sai tên thuộc tính.
- Vị trí dòng code gây lỗi: employees = relationship("Employee", back_populates="department_id") (trong class Department)
- Nguyên nhân gây lỗi: Thuộc tính back_populates phải ánh xạ với tên "thuộc tính quan hệ" (department) ở class Employee, không được trỏ vào "cột khóa ngoại" (department_id).
- Cách khắc phục: Đổi "department_id" thành "department".
  Sửa thành: employees = relationship("Employee", back_populates="department")

3. Lỗi ở quan hệ N-N (Nhân viên <-> Dự án)
- Tên lỗi: Thiếu tham số bảng trung gian (secondary) trong cấu hình quan hệ Nhiều - Nhiều.
- Vị trí dòng code gây lỗi: 
  + projects = relationship("Project", back_populates="employees") (trong class Employee)
  + employees = relationship("Employee", back_populates="projects") (trong class Project)
- Nguyên nhân gây lỗi: SQLAlchemy không thể tự động map quan hệ N-N nếu không được khai báo rõ ràng bảng trung gian nào (employee_project) sẽ đứng ra làm cầu nối liên kết.
- Cách khắc phục: Thêm tham số secondary=employee_project vào cả hai bên cấu hình của relationship.
  Sửa thành: projects = relationship("Project", secondary=employee_project, back_populates="employees") (và tương tự cho class Project)
"""

from sqlalchemy import Column, Integer, String, ForeignKey, Table
from sqlalchemy.orm import relationship
from database import Base

employee_project = Table(
    "employee_project", 
    Base.metadata,
    Column("employee_id", Integer, ForeignKey("employees.id"), primary_key=True),
    Column("project_id", Integer, ForeignKey("projects.id"), primary_key=True)
)

class Department(Base):
    __tablename__ = "departments"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    
    employees = relationship("Employee", back_populates="department")

class Employee(Base):
    __tablename__ = "employees"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    
    department_id = Column(Integer, ForeignKey("departments.id"))
    department = relationship("Department", back_populates="employees")
    
    device = relationship("Device", back_populates="employee", uselist=False)
    
    projects = relationship("Project", secondary=employee_project, back_populates="employees")

class Device(Base):
    __tablename__ = "devices"
    
    id = Column(Integer, primary_key=True, index=True)
    serial_number = Column(String(50), unique=True, nullable=False)
    
    employee_id = Column(Integer, ForeignKey("employees.id"))
    employee = relationship("Employee", back_populates="device")

class Project(Base):
    __tablename__ = "projects"
    
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(100), nullable=False)
    
    employees = relationship("Employee", secondary=employee_project, back_populates="projects")
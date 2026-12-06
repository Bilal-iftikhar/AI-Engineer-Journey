from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from models import Employee, EmployeeLog


def create_employee_with_log(
    db: Session,
    name: str,
    email: str,
    department_id: int
):
    try:
        # Operation 1: Create employee
        employee = Employee(
            name=name,
            email=email,
            department_id=department_id
        )

        db.add(employee)
        db.flush()

        # Operation 2: Create employee log
        log = EmployeeLog(
            employee_id=employee.id,
            action="Employee created"
        )

        db.add(log)

        # Save both operations
        db.commit()

        db.refresh(employee)

        return employee

    except IntegrityError:
        db.rollback()
        raise

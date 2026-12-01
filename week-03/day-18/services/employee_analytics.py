from sqlalchemy import func
from sqlalchemy.orm import Session
from models import Employee, Department


def get_employee_statistics(db: Session):

    total_employees = (
        db.query(func.count(Employee.id)).scalar()
    )

    average_salary = (
        db.query(func.avg(Employee.salary)).scalar()
    )

    highest_salary = (
        db.query(func.max(Employee.salary)).scalar()
    )

    lowest_salary = (
        db.query(func.min(Employee.salary)).scalar()
    )

    return {
        "total_employees": total_employees,
        "average_salary": float(average_salary) if average_salary is not None else None,
        "highest_salary": float(highest_salary) if highest_salary is not None else None,
        "lowest_salary": float(lowest_salary) if lowest_salary is not None else None,
    }

def employee_stats_by_dept(db):
    employee_department = db.query(
        Department.department_name,
        func.count(Employee.id).label("total_employees"),
        func.avg(Employee.salary).label("average_salary")
    ).join(
        Department,
        Department.id == Employee.department_id
    ).group_by(
        Department.id,
        Department.department_name
    ).having(func.count(Employee.id) > 2).all()

    return [
        {
            "department": department,
            "total_employees": total,
            "average_salary" : (float(average_salary)
                if average_salary is not None
                else None)
        }
        for department, total, average_salary in employee_department
    ]

def get_employees_above_average_salary(db: Session):
    # Your implementation
    average_salary = db.query(
        func.avg(Employee.salary)
    ).scalar_subquery()

    employees = db.query(Employee).filter(
        Employee.salary > average_salary
    ).all()

    return employees
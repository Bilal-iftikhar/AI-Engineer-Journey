
const employees = [
    {
        id: 1,
        name: "Ali",
        department: "IT",
        salary: 50000
    },
    {
        id: 2,
        name: "Ahmed",
        department: "HR",
        salary: 60000
    },
    {
        id: 3,
        name: "Bilal",
        department: "Finance",
        salary: 85000
    }
];

// GET all employees
const getAllEmployees = (req, res) => {
    res.status(200).json({
        success: true,
        count: employees.length,
        data: employees
    });
};

// GET employee by ID
const getEmployeeById = (req, res) => {
    const id = Number(req.params.id);

    const employee = employees.find(
        emp => emp.id === id
    );

    if (!employee) {
        return res.status(404).json({
            success: false,
            message: "Employee not found"
        });
    }

    res.status(200).json({
        success: true,
        data: employee
    });
};

const saveEmployee = (req, res) => {
    const { name, department, salary } = req.body;

    // Validate required fields
    if (!name || !department || salary === undefined) {
        return res.status(400).json({
            success: false,
            message: "Name, department and salary are required"
        });
    }

    const newId = employees.length > 0
        ? Math.max(...employees.map(emp => emp.id)) + 1
        : 1;
    // Create employee
    const newEmployee = {
        id: newId,
        name,
        department,
        salary
    };
    employees.push(newEmployee);
    console.log('Received:', newEmployee);

  res.status(201).json({
        success: true,
        message: "Employee created successfully",
        data: newEmployee
  });
}

const updateEmployee = (req, res) => {
    const id = Number(req.params.id);
    const { name, department, salary } = req.body;

    const employee = employees.find(
        emp => emp.id === id
    );

    if (!employee) {
        return res.status(404).json({
            success: false,
            message: "Employee not found"
        });
    }
    employee.name       = name
    employee.department = department
    employee.salary     = salary

    res.status(201).json({
        success: true,
        message: "Employee updated successfully",
        data: employee
    });

}
const deleteEmployee = (req, res) => {
    const id = Number(req.params.id);
    const index = employees.findIndex(
        emp => emp.id === id
    );

     if (index === -1) {
        return res.status(404).json({
            success: false,
            message: "Employee not found"
        });
    }
    const deletedEmployee = employees[index];
    employees.splice(index, 1);
    res.status(201).json({
        success: true,
        message: "Employee Deleted Successfully",
        data: deletedEmployee
    });
}

module.exports = {
    getAllEmployees,
    getEmployeeById,
    saveEmployee,
    updateEmployee,
    deleteEmployee
};

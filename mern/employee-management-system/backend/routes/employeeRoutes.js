const express = require("express");

const router = express.Router();

const {
    getAllEmployees,
    getEmployeeById,
    saveEmployee,
    updateEmployee,
    deleteEmployee
} = require("../controllers/employeeController");

// GET all employees
router.get("/", getAllEmployees);

// GET employee by ID
router.get("/:id", getEmployeeById);

//POST Create an employee
router.post("/", saveEmployee);

//PUT update an employee
router.put("/:id", updateEmployee);

//Delete Delete an employee
router.delete("/:id", deleteEmployee);

module.exports = router;
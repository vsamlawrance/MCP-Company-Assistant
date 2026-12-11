import json
import pyodbc
from mcp.server import MCPServer

mcp = MCPServer("Company Assistant")


def get_db_connection():
    """Create a connection to the CompanyDB SQL Server database."""

    connection_string = (
        "DRIVER={ODBC Driver 18 for SQL Server};"
        "SERVER=localhost\\SQLEXPRESS;"
        "DATABASE=CompanyDB;"
        "Trusted_Connection=yes;"
        "Encrypt=yes;"
        "TrustServerCertificate=yes;"
    )

    return pyodbc.connect(connection_string)



@mcp.tool()
def get_employee_details(employee_id: int) -> dict:
    """Retrieve employee details from CompanyDB using employee ID."""

    # Input validation
    if not isinstance(employee_id, int) or employee_id <= 0:
        return {
            "success": False,
            "message": "Employee ID must be a positive integer."
        }

    try:
        connection = get_db_connection()

        try:
            cursor = connection.cursor()

            cursor.execute(
                """
                SELECT EmployeeID, Name, Department, Designation, Email
                FROM Employees
                WHERE EmployeeID = ?
                """,
                (employee_id,)
            )

            row = cursor.fetchone()

            if row is None:
                return {
                    "success": False,
                    "message": f"Employee {employee_id} not found."
                }

            return {
                "success": True,
                "employee_id": row.EmployeeID,
                "name": row.Name,
                "department": row.Department,
                "designation": row.Designation,
                "email": row.Email
            }

        finally:
            connection.close()

    except pyodbc.Error:
        return {
            "success": False,
            "message": "Unable to retrieve employee details from the database."
        }


@mcp.tool()
def get_employee_details(employee_id: int) -> dict:
    """Retrieve employee details from CompanyDB using employee ID."""

    # Input validation
    if not isinstance(employee_id, int) or employee_id <= 0:
        return {
            "success": False,
            "message": "Employee ID must be a positive integer."
        }

    try:
        connection = get_db_connection()

        try:
            cursor = connection.cursor()

            cursor.execute(
                """
                SELECT EmployeeID, Name, Department, Designation, Email
                FROM Employees
                WHERE EmployeeID = ?
                """,
                (employee_id,)
            )

            row = cursor.fetchone()

            if row is None:
                return {
                    "success": False,
                    "message": f"Employee {employee_id} not found."
                }

            return {
                "success": True,
                "employee_id": row.EmployeeID,
                "name": row.Name,
                "department": row.Department,
                "designation": row.Designation,
                "email": row.Email
            }

        finally:
            connection.close()

    except pyodbc.Error:
        return {
            "success": False,
            "message": "Unable to retrieve employee details from the database."
        }



@mcp.tool()
def search_employees_by_department(department: str) -> list:
    """Retrieve employees belonging to a specific department."""
    try:
        connection = get_db_connection()
        try:
            cursor = connection.cursor()

            cursor.execute("""
                SELECT EmployeeID, Name, Department, Designation, Email
                FROM Employees
                WHERE Department = ?
            """, (department,))

            rows = cursor.fetchall()

            employees = []

            for row in rows:
                employees.append({
                    "employee_id": row.EmployeeID,
                    "name": row.Name,
                    "department": row.Department,
                    "designation": row.Designation,
                    "email": row.Email
                })

            return employees

        finally:
            connection.close()

    except pyodbc.Error:
        return {"error": "Unable to search employees."}
    
@mcp.resource("company://employees")
def get_employee_directory() -> str:
    """Provide the complete company employee directory."""

    try:
        connection = get_db_connection()

        try:
            cursor = connection.cursor()

            cursor.execute("""
                SELECT EmployeeID, Name, Department,
                       Designation, Email
                FROM Employees
            """)

            rows = cursor.fetchall()

            employees = []

            for row in rows:
                employees.append({
                    "employee_id": row.EmployeeID,
                    "name": row.Name,
                    "department": row.Department,
                    "designation": row.Designation,
                    "email": row.Email
                })

            return json.dumps(employees, indent=4)

        finally:
            connection.close()

    except pyodbc.Error:
        return json.dumps({
            "error": "Unable to retrieve employee directory."
        })

@mcp.prompt()
def employee_analysis(department: str) -> str:
    """Generate instructions to analyze employees in a department."""

    return f"""
    You are a professional company data analyst.

    Analyze the employees belonging to the {department} department.

    Provide the following information:

    1. Total number of employees.
    2. Employee names.
    3. Employee designations.
    4. Summary of the department.

    Important:
    - Use only the employee data provided.
    - Do not invent employee information.
    - Present the results in a clear and structured format.
    """

if __name__ == "__main__":
    mcp.run()

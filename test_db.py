
import pyodbc

# Database connection configuration
connection_string = (
    "DRIVER={ODBC Driver 18 for SQL Server};"
    "SERVER=localhost\\SQLEXPRESS;"
    "DATABASE=CompanyDB;"
    "Trusted_Connection=yes;"
    "Encrypt=yes;"
    "TrustServerCertificate=yes;"
)

try:
    # Establish database connection
    connection = pyodbc.connect(connection_string)

    print("Connected to SQL Server successfully!")

    cursor = connection.cursor()

    # Execute SQL query
    cursor.execute("SELECT * FROM Employees")

    # Retrieve records
    employees = cursor.fetchall()

    print("\nEmployee Records:")

    for employee in employees:
        print(employee)

    cursor.close()
    connection.close()

except pyodbc.Error as error:
    print("Database connection failed!")
    print(error)

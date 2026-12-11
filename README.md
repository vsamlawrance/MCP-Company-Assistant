
# Company Database AI Assistant

## Project Overview

A local AI-powered company database assistant built using Python, Model Context Protocol (MCP), Microsoft SQL Server, and Ollama.

It allows users to retrieve employee information through natural-language questions.

## Technologies Used

- Python
- Model Context Protocol (MCP)
- Microsoft SQL Server Express
- pyodbc
- Ollama
- Qwen 2.5 7B

## Architecture

User
  |
  v
Python MCP Client
  |
  v
Ollama LLM (Qwen 2.5 7B)
  |
  v
MCP Tool Calling
  |
  v
Python MCP Server
  |
  v
Microsoft SQL Server
  |
  v
Employee Data

## Features

- Retrieve employee details by ID.
- Retrieve all employees.
- Search employees by department.
- Access employee directory through MCP resources.
- Generate department analysis instructions through MCP prompts.
- Natural-language interaction using a local LLM.
- Session-based conversation history.
- Input validation and parameterized SQL queries.

## Database

Database: CompanyDB

Table: Employees

Columns:
- EmployeeID
- Name
- Department
- Designation
- Email

## How to Run

1. Activate the virtual environment.

   .venv\Scripts\activate

2. Start Ollama and ensure Qwen is available.

   ollama run qwen2.5:7b

3. Open another terminal and run the client.

   python client/main.py

## Security

- Parameterized SQL queries.
- Employee ID validation.
- Read-only database operations.
- Database error handling.
- Local execution using MCP stdio transport.

## Project Status

Core implementation and functional testing completed.

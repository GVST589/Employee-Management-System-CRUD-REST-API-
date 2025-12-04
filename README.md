Employee Management System (Django + REST API)

A simple and clean Employee Management System built using Python, Django, and SQLite.
This project allows users to Create, Read, Update, and Delete (CRUD) employee records, with user authentication and REST API support.
It is designed as a beginner-friendly full-stack application to understand real-world web development.

🚀 Features
🔐 Authentication

User registration & login

Django authentication system

Login-required access for employee dashboard

📝 Employee CRUD

Add new employees

View all employees in a clean UI table

Edit employee information

Delete employees with confirmation

🌐 REST API Endpoints

GET list of employees

POST create new employee

PUT update an existing employee

DELETE remove employee record

JSON response using Django REST Framework

🗂️ Database

SQLite (default Django DB)

Employee model containing:

Name

Email

Department

Salary

Date Joined

🛠️ Tech Stack

Frontend

HTML5, CSS3

Django Template Engine

Backend

Python

Django

Django REST Framework

Database

SQLite

📁 Project Structure
Employee_management/
│── employee/
│   ├── models.py
│   ├── views.py
│   ├── urls.py
│   ├── templates/
│       ├── employee_list.html
│       ├── employee_form.html
│       ├── employee_confirm_delete.html
│── Employee_management/
│   ├── settings.py
│   ├── urls.py
│── db.sqlite3
│── manage.py

▶️ How to Run the Project
1️⃣ Clone the Repository
git clone https://github.com/<your-username>/employee-management-system.git
cd employee-management-system

2️⃣ Create Virtual Environment
python -m venv venv
source venv/bin/activate   # Mac/Linux
venv\Scripts\activate     # Windows

3️⃣ Install Requirements
pip install -r requirements.txt

4️⃣ Run Migrations
python manage.py migrate

5️⃣ Start Server
python manage.py runserver


Open in browser:
👉 http://127.0.0.1:8000/

🔗 API Endpoints
Method	Endpoint	Description
GET	/api/employee/	Get all employees
POST	/api/add/	Create employee
PUT	/api/update/id/	Update employee
DELETE	/api/delete/id/	Delete employee
🎯 Learning Outcomes

This project helped me understand:

Building full CRUD features in Django

Working with Django Models and ORM

Creating reusable HTML templates

Implementing user authentication

Designing REST APIs using DRF

Handling form validation & error messages

SQLite database operations

Clean UI development using templates

📌 Future Improvements

Pagination for employee list

Role-based authentication (Admin/User)

Search & filter employees

Export attendance reports

Docker container support

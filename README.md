# Hostel Complaint Portal

A full-stack hostel complaint management system built using FastAPI, SQLite, HTML, CSS, and JavaScript.

## Features

### Authentication

* User Registration
* User Login
* Password Hashing using bcrypt
* JWT Authentication

### Authorization

* Students can create complaints

* Students can view their own complaints

* Students can delete their own complaints

* Wardens can view all complaints

* Wardens can resolve complaints

* Wardens can delete resolved complaints

### Backend

* FastAPI
* SQLite Database
* REST APIs
* HTTP Status Codes
* JWT Authentication
* bcrypt Password Hashing

### Frontend

* HTML
* CSS
* JavaScript
* Fetch API
* Local Storage

## Tech Stack

* FastAPI
* SQLite
* HTML
* CSS
* JavaScript
* JWT
* bcrypt

## Project Structure

backend/

* main.py
* db.py
* models.py
* utils.py

frontend/

* index.html
* login.html
* register.html
* complaints.html

## Setup

1. Clone the repository

2. Create a virtual environment

```bash
python -m venv venv
```

3. Activate the virtual environment

Windows:

```bash
venv\Scripts\activate
```

4. Install dependencies

```bash
pip install fastapi uvicorn python-jose bcrypt
```

5. Start the FastAPI server

```bash
uvicorn main:app --reload
```

6. Open the frontend pages in your browser.


### Create Sample Warden Account

To create a sample warden account, run:

```bash
python add_warden.py
```

You can then log in using:

Username: `warden`

Password: `admin123`



## Future Improvements

* Deploy application online
* Add password reset functionality
* Improve UI/UX
* Add complaint categories
* Add complaint history

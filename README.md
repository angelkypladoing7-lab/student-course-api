# Student Course API

## Project Description
A simple backend API for a university student portal
using Python and Flask.

## Requirements
- Python
- Flask
- Flask-CORS
- Gunicorn

## Installation

Install the required packages:

pip install -r requirements.txt

## Run the Application

python app.py

## API Endpoints

1. GET /api/health
   - Checks if the API is running.

2. GET /api/courses
   - Displays all available courses.

3. GET /api/courses/1
   - Displays a specific course.

4. GET /api/courses/9999
   - Returns a 404 error if the course is not found.

## Render Deployment

Build Command:
pip install -r requirements.txt

Start Command:
gunicorn app:app

## Testing

Test the following endpoints:

- /api/health
- /api/courses
- /api/courses/1
- /api/courses/9999

## Project Limitations

- Uses fictional sample data.
- Does not have a database.
- Does not store real student information.
- Read-only API.

import os
from flask import Flask, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

courses = [
    {
        "id": 1,
        "code": "ITAS 3228",
        "name": "Web and Mobile Development",
        "description": "Introduction to web and mobile applications."
    },
    {
        "id": 2,
        "code": "ITAS 3215",
        "name": "System Integration and Architecture",
        "description": "Fundamentals of system integration."
    },
    {
        "id": 3,
        "code": "ITAS 3207",
        "name": "Database Management",
        "description": "Introduction to database systems."
    },
    {
        "id": 4,
        "code": "ITAS 3231",
        "name": "Information Assurance and Security",
        "description": "Basic information security principles."
    },
    {
        "id": 5,
        "code": "ITAS 3240",
        "name": "Systems Analysis and Design",
        "description": "Analysis and design of information systems."
    }
]


@app.route("/")
def home():
    return jsonify({
        "message": "Student Course API is running",
        "endpoints": [
            "/api/health",
            "/api/courses",
            "/api/courses/1"
        ]
    }), 200


@app.route("/api/health", methods=["GET"])
def health():
    return jsonify({
        "status": "success",
        "message": "Student Course API is running"
    }), 200


@app.route("/api/courses", methods=["GET"])
def get_courses():
    return jsonify(courses), 200


@app.route("/api/courses/<int:course_id>", methods=["GET"])
def get_course(course_id):
    course = next(
        (item for item in courses if item["id"] == course_id),
        None
    )

    if course is None:
        return jsonify({
            "error": "Course not found",
            "course_id": course_id
        }), 404

    return jsonify(course), 200


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=False)

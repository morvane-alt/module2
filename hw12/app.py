import csv
from flask import Flask, request, jsonify

app = Flask(__name__)

FILE = "students.csv"
FIELDS = ["id", "first_name", "last_name", "age"]


def get_students():
    with open(FILE, "r", newline="", encoding="utf-8") as file:
        return list(csv.DictReader(file))


def save_students(students):
    with open(FILE, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(students)


def create_file():
    try:
        with open(FILE, "x", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=FIELDS)
            writer.writeheader()
    except FileExistsError:
        pass


@app.route("/students", methods=["GET"])
def get_all_students():
    students = get_students()
    for student in students:
        student["id"] = int(student["id"])
        student["age"] = int(student["age"])
    return jsonify(students)


@app.route("/students/<int:student_id>", methods=["GET"])
def get_student(student_id):
    students = get_students()

    for student in students:
        if int(student["id"]) == student_id:
            student["id"] = int(student["id"])
            student["age"] = int(student["age"])
            return jsonify(student)

    return jsonify({"error": "Student not found"}), 404


@app.route("/students/lastname/<last_name>", methods=["GET"])
def get_student_by_last_name(last_name):
    students = get_students()
    result = []

    for student in students:
        if student["last_name"].lower() == last_name.lower():
            student["id"] = int(student["id"])
            student["age"] = int(student["age"])
            result.append(student)

    if len(result) == 0:
        return jsonify({"error": "Students not found"}), 404

    return jsonify(result)


@app.route("/students", methods=["POST"])
def add_student():
    data = request.get_json()

    if not data:
        return jsonify({"error": "Empty request"}), 400

    if set(data.keys()) != {"first_name", "last_name", "age"}:
        return jsonify({"error": "Send first_name, last_name and age only"}), 400

    if not isinstance(data["first_name"], str) or not data["first_name"].strip():
        return jsonify({"error": "first_name must be a non-empty string"}), 400
    if not isinstance(data["last_name"], str) or not data["last_name"].strip():
        return jsonify({"error": "last_name must be a non-empty string"}), 400
    if type(data["age"]) != int or data["age"] < 0:
        return jsonify({"error": "age must be a non-negative integer"}), 400

    students = get_students()

    if len(students) == 0:
        new_id = 1
    else:
        new_id = max(int(student["id"]) for student in students) + 1

    student = {
        "id": str(new_id),
        "first_name": data["first_name"].strip(),
        "last_name": data["last_name"].strip(),
        "age": str(data["age"])
    }

    students.append(student)
    save_students(students)

    student["id"] = int(student["id"])
    student["age"] = int(student["age"])
    return jsonify(student), 201


@app.route("/students/<int:student_id>", methods=["PUT"])
def update_student(student_id):
    data = request.get_json()

    if not data:
        return jsonify({"error": "Empty request"}), 400

    if set(data.keys()) != {"first_name", "last_name", "age"}:
        return jsonify({"error": "Send first_name, last_name and age only"}), 400

    if not isinstance(data["first_name"], str) or not data["first_name"].strip():
        return jsonify({"error": "first_name must be a non-empty string"}), 400
    if not isinstance(data["last_name"], str) or not data["last_name"].strip():
        return jsonify({"error": "last_name must be a non-empty string"}), 400
    if type(data["age"]) != int or data["age"] < 0:
        return jsonify({"error": "age must be a non-negative integer"}), 400

    students = get_students()

    for student in students:
        if int(student["id"]) == student_id:
            student["first_name"] = data["first_name"].strip()
            student["last_name"] = data["last_name"].strip()
            student["age"] = str(data["age"])
            save_students(students)

            student["id"] = int(student["id"])
            student["age"] = int(student["age"])
            return jsonify(student)

    return jsonify({"error": "Student not found"}), 404


@app.route("/students/<int:student_id>", methods=["PATCH"])
def update_age(student_id):
    data = request.get_json()

    if not data:
        return jsonify({"error": "Empty request"}), 400

    if set(data.keys()) != {"age"}:
        return jsonify({"error": "Send age only"}), 400

    if type(data["age"]) != int or data["age"] < 0:
        return jsonify({"error": "age must be a non-negative integer"}), 400

    students = get_students()

    for student in students:
        if int(student["id"]) == student_id:
            student["age"] = str(data["age"])
            save_students(students)

            student["id"] = int(student["id"])
            student["age"] = int(student["age"])
            return jsonify(student)

    return jsonify({"error": "Student not found"}), 404


@app.route("/students/<int:student_id>", methods=["DELETE"])
def delete_student(student_id):
    students = get_students()
    new_students = []

    for student in students:
        if int(student["id"]) != student_id:
            new_students.append(student)

    if len(students) == len(new_students):
        return jsonify({"error": "Student not found"}), 404

    save_students(new_students)
    return jsonify({"message": "Student deleted successfully"})


if __name__ == "__main__":
    create_file()
    app.run(debug=True)
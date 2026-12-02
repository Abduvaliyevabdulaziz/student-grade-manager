from flask import Flask, render_template_string, request, redirect
from grades import (
    average_grade as calculate_average_grade,
    highest_grade as find_highest_grade,
    parse_grade,
)

app = Flask(__name__)

students = []

@app.route('/')
def index():
    return render_template_string('''
        <!DOCTYPE html>
        <html>
        <head>
            <title>Student Records</title>
        </head>
        <body>
            <h1>Student Records</h1>
            <form method="post">
                <label for="name">Name:</label>
                <input type="text" id="name" name="name"><br><br>
                <label for="grade">Grade:</label>
                <input type="number" id="grade" name="grade"><br><br>
                <input type="submit" value="Add Student">
            </form>
            <table border="1">
                <tr>
                    <th>ID</th>
                    <th>Name</th>
                    <th>Grade</th>
                    <th>Delete</th>
                </tr>
                {% for student in students %}
                <tr>
                    <td style="color: blue;">{{ student['id'] }}</td>
                    <td style="color: green;">{{ student['name'] }}</td>
                    <td style="color: red;">{{ student['grade'] }}</td>
                    <td><a href="/delete/{{ student['id'] }}">Delete</a></td>
                </tr>
                {% endfor %}
            </table>
        </body>
        </html>
    ''')

@app.route('/', methods=['POST'])
def add_student():
    name = request.form['name']
    grade = request.form['grade']
    try:
        grade = parse_grade(grade)
        if not name:
            raise ValueError("Invalid input.")
        students.append({'id': len(students) + 1, 'name': name, 'grade': grade})
        return redirect('/')
    except ValueError as e:
        return f"Error: {e}"

@app.route('/average_grade')
def average_grade():
    if not students:
        return "No students registered."
    grades = [student['grade'] for student in students]
    return f"Average Grade: {calculate_average_grade(grades):.2f}"

@app.route('/highest_grade')
def highest_grade():
    if not students:
        return "No students registered."
    grades = [student['grade'] for student in students]
    return f"Highest Grade: {find_highest_grade(grades)}"

@app.route('/delete/<int:id>')
def delete_student(id):
    global students
    students = [student for student in students if student['id'] != id]
    return redirect('/')

@app.route('/count_students')
def count_students():
    return f"Number of Students: {len(students)}"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)

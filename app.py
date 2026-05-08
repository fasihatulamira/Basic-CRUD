from flask import Flask, render_template, request, redirect, url_for
import mysql.connector

app = Flask(__name__)

#connect to mysql database
db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Ceah_3007",
    database="crud"
)
cursor = db.cursor()

# route for index.html
@app.route('/')
def index():
    cursor.execute("SELECT * FROM students")
    students = cursor.fetchall()
    return render_template('index.html', students=students)

# route for adding students
@app.route('/add', methods=['POST'])
def add_student():
    name = request.form['name']
    age = request.form['age']
    grade = request.form['grade']
    cursor.execute("INSERT INTO students (name, age, grade) VALUES (%s, %s, %s)", (name, age, grade))
    db.commit()
    return redirect(url_for('index'))

# route for deleting students
@app.route('/delete/<int:id>', methods=['POST'])
def delete_student(id):
    cursor.execute("DELETE FROM students WHERE id = %s", (id,))
    db.commit()
    return redirect(url_for('index'))

# route for editing students
@app.route('/edit/<int:id>', methods=['POST'])
def edit_student(id):
    name = request.form['name']
    age = request.form['age']
    grade = request.form['grade']
    cursor.execute("UPDATE students SET name = %s, age = %s, grade = %s WHERE id = %s", (name, age, grade, id))
    db.commit()
    return redirect(url_for('index'))


if __name__ == '__main__':
    app.run(debug=True)
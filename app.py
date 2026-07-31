from flask import Flask, render_template, request
import os
import pandas as pd

app = Flask(__name__)

UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/upload", methods=["POST"])
def upload():

    if "excel" not in request.files:
        return "لم يتم اختيار ملف"

    file = request.files["excel"]

    if file.filename == "":
        return "لم يتم اختيار ملف"

    filepath = os.path.join(app.config["UPLOAD_FOLDER"], file.filename)
    file.save(filepath)

    try:
        df = pd.read_excel(filepath)
    except Exception as e:
        return f"خطأ في قراءة ملف Excel: {e}"

    # التأكد من وجود الأعمدة المطلوبة
    required_columns = [
        "Student Name",
        "Mother Phone",
        "Attendance",
        "Homework",
        "Grade",
        "Notes"
    ]

    for col in required_columns:
        if col not in df.columns:
            return f"العمود '{col}' غير موجود في ملف Excel."

    students = df.to_dict(orient="records")

    return render_template("students.html", students=students)


if __name__ == "__main__":
    app.run(debug=True)
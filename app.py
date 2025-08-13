from flask import Flask, render_template, redirect, url_for, flash
from forms import EnrollmentForm

app = Flask(__name__)
app.secret_key = "supersecretkey"

@app.route("/", methods=["GET", "POST"])
def enroll():
    form = EnrollmentForm()
    if form.validate_on_submit():
        name = form.student_name.data
        course_label = dict(form.course.choices)[form.course.data]
        flash(f"Hi {name}, you enrolled in {course_label}!", "success")
        return redirect(url_for("enroll"))
    return render_template("enroll.html", form=form)


if __name__ == "__main__":
    app.run(debug=False)

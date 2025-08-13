from flask import Flask, render_template, flash, redirect, url_for
from flask_wtf import FlaskForm
from wtforms import StringField, TextAreaField, SubmitField
from wtforms.validators import DataRequired, Email, Length

app = Flask(__name__)
app.secret_key = "supersecretkey"  # Change in production


class ContactForm(FlaskForm):
    name = StringField("Name", validators=[DataRequired()])
    email = StringField("Email", validators=[DataRequired(), Email()])
    subject = StringField("Subject", validators=[DataRequired()])
    message = TextAreaField("Message", validators=[DataRequired(), Length(min=20)])
    submit = SubmitField("Send Message")


@app.route("/")
def home_page():
    # ✅ function name changed to avoid naming conflict
    return redirect(url_for("contact_page"))


@app.route("/contact", methods=["GET", "POST"])
def contact_page():
    form = ContactForm()
    if form.validate_on_submit():
        flash(f"Thank you {form.name.data}, we have received your message!", "success")
        return redirect(url_for("contact_page"))
    return render_template("contact.html", form=form)


if __name__ == "__main__":
    app.run(debug=True)

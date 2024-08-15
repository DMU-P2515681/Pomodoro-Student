from flask_wtf import FlaskForm
from wtforms import DateField, IntegerField, StringField, PasswordField, SubmitField, BooleanField, TextAreaField, TimeField
from wtforms.validators import DataRequired, Length, Email, ValidationError
from .models import User
from flask_wtf.csrf import CSRFProtect

csrf = CSRFProtect()

class RegistrationForm(FlaskForm):
    username = StringField('Username', validators=[DataRequired(), Length(min=2, max=20)])
    email = StringField('Email', validators=[DataRequired(), Email()])
    password = PasswordField('Password', validators=[DataRequired(), Length(min=6)])
    submit = SubmitField('Sign Up')

    def validate_username(self, username):
        user = User.query.filter_by(username=username.data).first()
        if user:
            raise ValidationError('That username is taken. Please choose a different one.')

    def validate_email(self, email):
        user = User.query.filter_by(email=email.data).first()
        if user:
            raise ValidationError('That email is taken. Please choose a different one.')
        
    
class LoginForm(FlaskForm):
    username = StringField('Username', validators=[DataRequired()])
    password = PasswordField('Password', validators=[DataRequired()])
    remember = BooleanField('Remember Me')
    submit = SubmitField('Login')


class ToggleActiveForm(FlaskForm):
    submit = SubmitField('Money')
    submit_practice = SubmitField('Practice')


class LogbookForm(FlaskForm):
    task = TextAreaField('Task or Focus For Today')
    date = DateField('Date of Study', format='%Y-%m-%d')
    time_start = TimeField('Study: Start Time', format='%H:%M')
    time_end = TimeField('Study: End Time', format='%H:%M')
    progress = TextAreaField('Progress')
    submit = SubmitField('Submit')

class NoteForm(FlaskForm):
    note = StringField('New Task')  # Make sure the field name matches across your form, model, and template
    submit = SubmitField('Add Task')

class TodoForm(FlaskForm):
    task = StringField('New Task')  # Make sure the field name matches across your form, model, and template
    submit = SubmitField('Add Task')
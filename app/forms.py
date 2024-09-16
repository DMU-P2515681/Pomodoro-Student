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
    submit_treats = SubmitField('Treats')
    submit_shopping = SubmitField('Shopping')
    submit_ltgoals = SubmitField('Long Term Goals')
    submit_futureplans = SubmitField('Future Plans')
    submit_rewards = SubmitField('Rewards')
    submit_grades = SubmitField('Grades')
    submit_notfailing = SubmitField('Not failing')
    submit_deadlines = SubmitField('Deadlines')
    submit_competition = SubmitField('Competition')
    submit_recognition = SubmitField('Recognition')
    submit_mixture = SubmitField('Mixture')
    submit_loveofsubject = SubmitField('Love of Subject')
    submit_enjoyment = SubmitField('Enjoyment')
    submit_selfmotivation = SubmitField('Self Motivation')
    submit_selflearning = SubmitField('Self Learning')
    submit_satisfaction = SubmitField('Satisfaction')
    submit_selfcompassion = SubmitField('Self Compassion')
    submit_mixture2 = SubmitField('Mixture')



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

class SubjectForm(FlaskForm):
    subject = StringField('Enter the subject you are studying')
    submit = SubmitField('Submit')

class MoodForm(FlaskForm):
    mood = StringField('Enter your current mood')
    submit = SubmitField('Submit')
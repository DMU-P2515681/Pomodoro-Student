import hmac
from flask import Flask, render_template, url_for, flash, redirect, request, jsonify
from app.forms import LogbookForm, LoginForm, MoodForm, NoteForm, RegistrationForm, SubjectForm, TodoForm, ToggleActiveForm
from app.models import Log, Notes, Todo, User
from app import app, db
from urllib.parse import urlsplit
from werkzeug.security import generate_password_hash, check_password_hash
from flask_login import login_user, current_user, logout_user, login_required
from flask_wtf.csrf import generate_csrf

import random
import os


@app.route('/', methods=['GET'])
def home_page():
    if current_user.is_authenticated:
        return redirect(url_for('main_page'))

    # Generate CSRF tokens for both forms
    csrf_token_login = generate_csrf()
    csrf_token_register = generate_csrf()

    return render_template('initialpage.html', login_form=LoginForm(), registration_form=RegistrationForm(), csrf_token_login=csrf_token_login, csrf_token_register=csrf_token_register)

@app.route('/register', methods=['POST'])
def register():
    if current_user.is_authenticated:
        logout_user()
    form = RegistrationForm()
    if form.validate_on_submit():
        new_user = User(id=random.randint(1000,1000000), username=form.username.data, email=form.email.data,
                        password_hash=generate_password_hash(form.password.data))
        db.session.add(new_user)
        try:
            db.session.commit()
            login_user(new_user)  # Log in the user immediately after registration
            flash(f'Registration for {form.username.data} received', 'success')
            return redirect(url_for('main_page', show_modal=True))
        except Exception as e:
             db.session.rollback()
        if User.query.filter_by(username=form.username.data).first():
             form.username.errors.append('This username is already taken. Please choose another')
        if User.query.filter_by(email=form.email.data).first():
             form.email.errors.append('This email address is already registered. Please choose another')
        flash(f'Registration failed', 'danger')
        return redirect(url_for('home_page'))
    else:
        flash('Invalid form submission', 'danger')
        return redirect(url_for('home_page'))

@app.route('/login', methods=['POST'])
def login():
    if current_user.is_authenticated:
        return redirect(url_for('main_page'))
    form = LoginForm()
    if form.validate_on_submit():
        user = User.query.filter_by(username=form.username.data).first()
        if user is None or not user.check_password(form.password.data):
            flash('Invalid username or password', 'danger')
            return redirect(url_for('home_page'))
        login_user(user, remember=form.remember.data)
        flash(f'Login for {form.username.data}', 'success')
        next_page = request.args.get('next')
        if not next_page or urlsplit(next_page).netloc != '':
            next_page = url_for('main_page')
        return redirect(next_page)
    else:
        flash('Invalid form submission', 'danger')
        return redirect(url_for('home_page'))
    
@app.route('/main_page', methods=['GET'])
@login_required
def main_page():
    subject, quote = subject_function()
    show_modal = request.args.get('show_modal', 'false').lower() == 'true'
    return render_template('main.html', show_modal=show_modal, subject=subject, quote=quote)






def subject_function():
    subject = current_user.subject  # Assuming the subject is already set in the user profile

    if current_user.subject:
        if 'maths' in current_user.subject:
            file_name = 'maths.txt'
        elif 'statistics' in current_user.subject:
            file_name = 'maths.txt'
        else:
            file_name = 'default.txt'  # Use a default file if no match

        # Read the content of the file to display in the modal
        file_path = os.path.join(os.path.dirname(__file__), f'data/{file_name}')
        try:
            with open(file_path, 'r') as file:
                quote = file.read().strip()  # Read the entire content and strip any extra whitespace
        except FileNotFoundError:
            quote = "File not found. Please set a valid subject."
    else:
        subject = "Your Chosen Subject"
        quote = "Please set a subject to get motivated!"
    
    return subject, quote



def mood_function():
    mood = current_user.mood  # Assuming the subject is already set in the user profile

    if current_user.mood:
        if 'happy' in current_user.mood:
            file_name = 'happy.txt'
        elif 'content' in current_user.mood:
            file_name = 'happy.txt'
        else:
            file_name = 'default2.txt'  # Use a default file if no match

        # Read the content of the file to display in the modal
        file_path = os.path.join(os.path.dirname(__file__), f'data/{file_name}')
        try:
            with open(file_path, 'r') as file:
                quote2 = file.read().strip()  # Read the entire content and strip any extra whitespace
        except FileNotFoundError:
            quote2 = "File not found. Please set a valid mood."
    else:
        mood = "Your Chosen Mood"
        quote2 = "Please set a mood to find out more!"
    
    return mood, quote2


@app.route('/intro_page', methods=['GET', 'POST'])
@login_required
def intro_page():
    form = ToggleActiveForm()
    subject_form = SubjectForm()
    mood_form = MoodForm()

    if subject_form.validate_on_submit():
        if subject_form.subject.data:  # Add a check to ensure data exists
            subject = subject_form.subject.data.lower()

        # Store the subject in the current_user object
            current_user.subject = subject

            db.session.commit()

            flash(f'Subject {subject} set successfully!', 'success')
            return redirect(url_for('intro_page', show_modal='true'))


    show_modal = request.args.get('show_modal', 'false').lower() == 'true'

  # Use the helper function to get subject and quote
    subject, quote =subject_function()

    if mood_form.validate_on_submit():
        if mood_form.mood.data:  # Add a check to ensure data exists
            mood = mood_form.mood.data.lower()

        # Store the subject in the current_user object
            current_user.mood = mood

            db.session.commit()

            flash(f'Mood {mood} set successfully!', 'success')
            return redirect(url_for('intro_page'))


  # Use the helper function to get subject and quote
    mood, quote2 = mood_function()


    if form.validate_on_submit():
        # Reset all preferences to False
        current_user.money = False
        current_user.treats = False
        current_user.shopping = False
        current_user.ltgoals = False
        current_user.futureplans = False
        current_user.rewards = False
        current_user.grades = False
        current_user.notfailing = False
        current_user.deadlines = False
        current_user.competition = False
        current_user.recognition = False
        current_user.mixture = False
        current_user.loveofsubject = False
        current_user.enjoyment = False
        current_user.selfmotivation = False
        current_user.selflearning = False
        current_user.satisfaction = False
        current_user.selfcompassion = False
        current_user.mixture2 = False

        # Set the selected preference to True
        if 'submit' in request.form:
            current_user.money = True
        elif 'submit_treats' in request.form:
            current_user.treats = True
        elif 'submit_shopping' in request.form:
            current_user.shopping = True
        elif 'submit_ltgoals' in request.form:
            current_user.ltgoals = True
        elif 'submit_futureplans' in request.form:
            current_user.futureplans = True
        elif 'submit_rewards' in request.form:
            current_user.rewards = True
        elif 'submit_grades' in request.form:
            current_user.grades = True
        elif 'submit_notfailing' in request.form:
            current_user.notfailing = True
        elif 'submit_deadlines' in request.form:
            current_user.deadlines = True
        elif 'submit_competition' in request.form:
            current_user.competition = True
        elif 'submit_recognition' in request.form:
            current_user.recognition = True
        elif 'submit_mixture' in request.form:
            current_user.mixture = True
        elif 'submit_loveofsubject' in request.form:
            current_user.loveofsubject = True
        elif 'submit_enjoyment' in request.form:
            current_user.enjoyment= True
        elif 'submit_selfmotivation' in request.form:
            current_user.selfmotivation = True
        elif 'submit_selflearning' in request.form:
            current_user.selflearning = True
        elif 'submit_satisfaction' in request.form:
            current_user.satisfaction = True
        elif 'submit_selfcompassion' in request.form:
            current_user.selfcompassion = True
        elif 'submit_mixture2' in request.form:
            current_user.mixture2 = True
        
        db.session.commit()
        flash('Your preference has been updated!', 'success')
        return redirect(url_for('intro_page'))

    
    

    return render_template('intro.html', subject_form=subject_form, show_modal=show_modal, subject=subject, quote=quote, mood_form=mood_form, quote2=quote2, mood=mood, form=form, money=current_user.money, treats=current_user.treats, shopping=current_user.shopping, 
                           ltgoals=current_user.ltgoals, futureplans=current_user.futureplans, rewards=current_user.rewards, grades=current_user.grades, notfailing=current_user.notfailing, 
                           deadlines=current_user.deadlines, competition=current_user.competition, recognition=current_user.recognition, mixture=current_user.mixture, mixture2=current_user.mixture2, 
                           loveofsubject=current_user.loveofsubject, enjoyment=current_user.enjoyment, selfmotivation=current_user.selfmotivation, selflearning=current_user.selflearning, 
                           satisfaction=current_user.satisfaction, selfcompassion=current_user.selfcompassion)

@app.route('/log_page', methods=['GET', 'POST'])
@login_required
def log_page():
    form = LogbookForm()
    todo_form = TodoForm()
    note_form = NoteForm()

    user_logs = Log.query.filter_by(user_id=current_user.id).all()
    user_todo = Todo.query.filter_by(user_id=current_user.id).all()
    user_note = Notes.query.filter_by(user_id=current_user.id).all()

    csrf_token_log = generate_csrf()
    
    if form.validate_on_submit():
        new_log = Log(
            task=form.task.data,
            date=form.date.data,
            time_start=form.time_start.data,  # Ensure this is a datetime.time object
            time_end=form.time_end.data,
            progress=form.progress.data,
            user_id=current_user.id
        )
        db.session.add(new_log)
        db.session.commit()
        flash('Log entry added successfully!', 'success')
        return redirect(url_for('log_page'))
    
    if note_form.validate_on_submit():
        new_note = Notes(
            note=note_form.note.data,
            user_id=current_user.id
        )
        db.session.add(new_note)
        db.session.commit()
        flash('Note added successfully!', 'success')
        return redirect(url_for('log_page'))

    if todo_form.validate_on_submit():
        new_todo = Todo(
            todo=todo_form.task.data,
            user_id=current_user.id
        )
        db.session.add(new_todo)
        db.session.commit()
        flash('Todo added successfully!', 'success')
        return redirect(url_for('log_page'))
    
    subject, quote = subject_function()

    return render_template('log.html', subject=subject, quote=quote, user_id=current_user.id, form=form, todo_form=todo_form, note_form=note_form, csrf_token_log=csrf_token_log, user_logs=user_logs, user_todo=user_todo, user_note=user_note)



@app.route('/edit/<int:id>', methods=['GET', 'POST'])
@login_required
def edit_page(id):
    log = Log.query.get_or_404(id)  
    
    if log.user_id != current_user.id:
        flash('You are not authorized to edit this log.', 'danger')
        return redirect(url_for('log_page'))
    
    form = LogbookForm()
    todo_form = TodoForm()
    note_form = NoteForm()

    if request.method == 'POST':
        if form.task.data or form.date.data or form.time_start.data or form.time_end.data or form.progress.data:
            if form.task.data:
                log.task = form.task.data
            if form.date.data:
                log.date = form.date.data
            if form.time_start.data:
                log.time_start = form.time_start.data
            if form.time_end.data:
                log.time_end = form.time_end.data
            if form.progress.data:
                log.progress = form.progress.data
            
            db.session.commit()  
            flash("Log updated successfully!", "success")
            return redirect(url_for('log_page'))
        else:
            flash("No updates made as no fields were provided.", "warning")
    
    csrf_token_log = generate_csrf()
    return render_template('log.html', form=form, todo_form=todo_form, note_form=note_form, csrf_token_log=csrf_token_log, user_logs=[log])


@app.route('/delete/<int:id>', methods=['POST'])
@login_required
def delete_log(id):
    log = Log.query.get_or_404(id)
    
    if log.user_id != current_user.id:
        flash('You are not authorized to delete this log.', 'danger')
        return redirect(url_for('log_page'))
    
    db.session.delete(log)
    db.session.commit()
    flash('Log deleted successfully!', 'success')
    return redirect(url_for('log_page'))



@app.route('/note_page', methods=['GET', 'POST'])
@login_required
def note_page():
    form = NoteForm()
    
    user_note = Notes.query.filter_by(user_id=current_user.id).all()
    
    if form.validate_on_submit():
        new_note = Notes(
            note=form.note.data,  # Adjust this to match the field name in your model
            user_id=current_user.id
        )
        db.session.add(new_note)
        db.session.commit()
        flash('Note added successfully!', 'success')
        return redirect(url_for('log_page'))
    
    return render_template('log.html', note_form=form, user_note=user_note)



@app.route('/editnote/<int:id>', methods=['GET', 'POST'])
@login_required
def edit_note(id):
    note = Notes.query.get_or_404(id)
    
    if note.user_id != current_user.id:
        flash('You are not authorized to edit this log.', 'danger')
        return redirect(url_for('log_page'))
    
    form = NoteForm(obj=note)
    
    if form.validate_on_submit():
        note.note = form.note.data  # Adjust this to match the field name in your form
        
        db.session.commit()  
        flash("Note updated successfully!", 'success')
        return redirect(url_for('log_page'))
    
    return render_template('log.html', note_form=form, user_note=[note])


@app.route('/deletenote/<int:id>', methods=['POST'])
@login_required
def delete_note(id):
    note = Notes.query.get_or_404(id)
    
    if note.user_id != current_user.id:
        flash('You are not authorized to delete this log.', 'danger')
        return redirect(url_for('log_page'))
    
    db.session.delete(note)
    db.session.commit()
    flash('Todo deleted successfully!', 'success')
    return redirect(url_for('log_page'))






@app.route('/todo_page', methods=['GET', 'POST'])
@login_required
def todo_page():
    form = TodoForm()
    
    user_todo = Todo.query.filter_by(user_id=current_user.id).all()
    
    if form.validate_on_submit():
        new_todo = Todo(
            todo=form.task.data,  # Adjust this to match the field name in your model
            user_id=current_user.id
        )
        db.session.add(new_todo)
        db.session.commit()
        flash('Todo added successfully!', 'success')
        return redirect(url_for('log_page'))
    
    return render_template('log.html', todo_form=form, user_todo=user_todo)


@app.route('/editToDo/<int:id>', methods=['GET', 'POST'])
@login_required
def edit_todo(id):
    todo = Todo.query.get_or_404(id)
    
    if todo.user_id != current_user.id:
        flash('You are not authorized to edit this log.', 'danger')
        return redirect(url_for('log_page'))
    
    form = TodoForm(obj=todo)
    
    if form.validate_on_submit():
        todo.todo = form.task.data  # Adjust this to match the field name in your form
        
        db.session.commit()  
        flash("Todo updated successfully!", 'success')
        return redirect(url_for('log_page'))
    
    return render_template('log.html', todo_form=form, user_todo=[todo])


@app.route('/deleteTodo/<int:id>', methods=['POST'])
@login_required
def delete_todo(id):
    todo = Todo.query.get_or_404(id)
    
    if todo.user_id != current_user.id:
        flash('You are not authorized to delete this log.', 'danger')
        return redirect(url_for('log_page'))
    
    db.session.delete(todo)
    db.session.commit()
    flash('Todo deleted successfully!', 'success')
    return redirect(url_for('log_page'))

@app.route('/complete_task/<int:id>', methods=['POST'])
@login_required
def complete_task(id):
    todo = Todo.query.get_or_404(id)
    
    if todo.user_id != current_user.id:
        flash('You are not authorized to complete this task.', 'danger')
        return redirect(url_for('log_page'))
    
    todo.completed = not todo.completed  # Toggle the completed status
    db.session.commit()
    flash('Task status updated successfully!', 'success')
    return redirect(url_for('log_page'))






@app.route('/resource_page', methods=['GET', 'POST'])
@login_required
def resource_page():
    subject, quote = subject_function()
    
    if 'maths' in subject:
        return render_template('resource2_page.html', subject=subject, quote=quote)
    elif 'statistics' in subject:
        return render_template('default_page.html', subject=subject, quote=quote)
    else:
        return render_template('resource_page.html', subject=subject, quote=quote)

@app.route('/mh_page', methods=['GET'])
@login_required
def mh_page():
    mood, quote2 = mood_function()
    
    if 'happy' in mood:
        return render_template('mentalh1_page.html', mood=mood, quote2=quote2)
    elif 'content' in mood:
        return render_template('mentalh2_page.html', mood=mood, quote2=quote2)
    else:
        return render_template('men_hea.html', mood=mood, quote2=quote2)



@app.route('/logout', methods=['GET'])
@login_required
def logout():
    logout_user()
    return redirect(url_for('home_page'))


@app.route('/random_quote', methods=['GET'])
@login_required
def random_quote():
    quote = ""
    quotetwo = ""
    quotethree = ""

    if current_user.money: # This is for the money button
        # Random quote from moneystop.txt
        file_path = os.path.join(os.path.dirname(__file__), 'data/moneystop.txt')
        with open(file_path, 'r') as file:
            quotes = [line.strip() for line in file]
            quote = random.choice(quotes)  # Ensure random quote selection

        # Random quote from moneysuccess.txt
        file_path_two = os.path.join(os.path.dirname(__file__), 'data/moneysuccess.txt')
        with open(file_path_two, 'r') as file:
            another_quotes = [line.strip() for line in file]
            quotetwo = random.choice(another_quotes)  # Ensure random quote selection

        # Random quote from moneyencourage.txt
        file_path_three = os.path.join(os.path.dirname(__file__), 'data/moneyencourage.txt')
        with open(file_path_three, 'r') as file:
            another_quote_three = [line.strip() for line in file]
            quotethree = random.choice(another_quote_three)  # Ensure random quote selection

    if current_user.treats: 
        file_path_treats = os.path.join(os.path.dirname(__file__), 'data/treatstop.txt')
        with open(file_path_treats, 'r') as file:
            treats_quotes = [line.strip() for line in file]
            quote = random.choice(treats_quotes)  # Ensure random quote selection

        file_path_treats_success = os.path.join(os.path.dirname(__file__), 'data/treatsuccess.txt')
        with open(file_path_treats_success, 'r') as file:
            treats_success_quotes = [line.strip() for line in file]
            quotetwo = random.choice(treats_success_quotes)  # Ensure random quote selection

        # Random quote from practiceencourage.txt
        file_path_treats_encourage = os.path.join(os.path.dirname(__file__), 'data/treatencourage.txt')
        with open(file_path_treats_encourage, 'r') as file:
            treats_encourage_quotes = [line.strip() for line in file]
            quotethree = random.choice(treats_encourage_quotes)  # Ensure random quote selection

    if current_user.shopping: # This is for the practice button
        # Random quote from practice.txt
        file_path_shopping = os.path.join(os.path.dirname(__file__), 'data/shoppingstop.txt')
        with open(file_path_shopping, 'r') as file:
            shopping_quotes = [line.strip() for line in file]
            quote = random.choice(shopping_quotes)  # Ensure random quote selection

        # Random quote from practicesuccess.txt
        file_path_shopping_success = os.path.join(os.path.dirname(__file__), 'data/shoppingsuccess.txt')
        with open(file_path_shopping_success, 'r') as file:
            shopping_success_quotes = [line.strip() for line in file]
            quotetwo = random.choice(shopping_success_quotes)  # Ensure random quote selection

        # Random quote from practiceencourage.txt
        file_path_shopping_encourage = os.path.join(os.path.dirname(__file__), 'data/shoppingencourage.txt')
        with open(file_path_shopping_encourage, 'r') as file:
            shopping_encourage_quotes = [line.strip() for line in file]
            quotethree = random.choice(shopping_encourage_quotes)  # Ensure random quote selection

    if current_user.ltgoals: # This is for the practice button
        file_path_ltgoals = os.path.join(os.path.dirname(__file__), 'data/ltgoalsstop.txt')
        with open(file_path_ltgoals, 'r') as file:
            ltgoals_quotes = [line.strip() for line in file]
            quote = random.choice(ltgoals_quotes)  # Ensure random quote selection

        file_path_ltgoals_success = os.path.join(os.path.dirname(__file__), 'data/ltgoalssuccess.txt')
        with open(file_path_ltgoals_success, 'r') as file:
            ltgoals_success_quotes = [line.strip() for line in file]
            quotetwo = random.choice(ltgoals_success_quotes)  # Ensure random quote selection

        file_path_ltgoals_encourage = os.path.join(os.path.dirname(__file__), 'data/ltgoalsencourage.txt')
        with open(file_path_ltgoals_encourage, 'r') as file:
            ltgoals_encourage_quotes = [line.strip() for line in file]
            quotethree = random.choice(ltgoals_encourage_quotes)  # Ensure random quote selection

    if current_user.futureplans: # This is for the practice button
        # Random quote from practice.txt
        file_path_futureplans = os.path.join(os.path.dirname(__file__), 'data/futureplansstop.txt')
        with open(file_path_futureplans, 'r') as file:
            futureplans_quotes = [line.strip() for line in file]
            quote = random.choice(futureplans_quotes)  # Ensure random quote selection

        # Random quote from practicesuccess.txt
        file_path_futureplans_success = os.path.join(os.path.dirname(__file__), 'data/futureplanssuccess.txt')
        with open(file_path_futureplans_success, 'r') as file:
            futureplans_success_quotes = [line.strip() for line in file]
            quotetwo = random.choice(futureplans_success_quotes)  # Ensure random quote selection

        # Random quote from practiceencourage.txt
        file_path_futureplans_encourage = os.path.join(os.path.dirname(__file__), 'data/futureplansencourage.txt')
        with open(file_path_futureplans_encourage, 'r') as file:
            futureplans_encourage_quotes = [line.strip() for line in file]
            quotethree = random.choice(futureplans_encourage_quotes)  # Ensure random quote selection
    
    if current_user.rewards: # This is for the practice button
        # Random quote from practice.txt
        file_path_rewards = os.path.join(os.path.dirname(__file__), 'data/rewardsstop.txt')
        with open(file_path_rewards, 'r') as file:
            rewards_quotes = [line.strip() for line in file]
            quote = random.choice(rewards_quotes)  # Ensure random quote selection

        # Random quote from practicesuccess.txt
        file_path_rewards_success = os.path.join(os.path.dirname(__file__), 'data/rewardssuccess.txt')
        with open(file_path_rewards_success, 'r') as file:
            rewards_success_quotes = [line.strip() for line in file]
            quotetwo = random.choice(rewards_success_quotes)  # Ensure random quote selection

        # Random quote from practiceencourage.txt
        file_path_rewards_encourage = os.path.join(os.path.dirname(__file__), 'data/rewardsencourage.txt')
        with open(file_path_rewards_encourage, 'r') as file:
            rewards_encourage_quotes = [line.strip() for line in file]
            quotethree = random.choice(rewards_encourage_quotes)  # Ensure random quote selection
    
    if current_user.grades: # This is for the practice button
        # Random quote from practice.txt
        file_path_grades = os.path.join(os.path.dirname(__file__), 'data/gradesstop.txt')
        with open(file_path_grades, 'r') as file:
            grades_quotes = [line.strip() for line in file]
            quote = random.choice(grades_quotes)  # Ensure random quote selection

        # Random quote from practicesuccess.txt
        file_path_grades_success = os.path.join(os.path.dirname(__file__), 'data/gradessuccess.txt')
        with open(file_path_grades_success, 'r') as file:
            grades_success_quotes = [line.strip() for line in file]
            quotetwo = random.choice(grades_success_quotes)  # Ensure random quote selection

        # Random quote from practiceencourage.txt
        file_path_grades_encourage = os.path.join(os.path.dirname(__file__), 'data/gradesencourage.txt')
        with open(file_path_grades_encourage, 'r') as file:
            grades_encourage_quotes = [line.strip() for line in file]
            quotethree = random.choice(grades_encourage_quotes)  # Ensure random quote selection
    
    if current_user.notfailing: # This is for the practice button
        # Random quote from practice.txt
        file_path_notfailing = os.path.join(os.path.dirname(__file__), 'data/notfailingstop.txt')
        with open(file_path_notfailing, 'r') as file:
            notfailing_quotes = [line.strip() for line in file]
            quote = random.choice(notfailing_quotes)  # Ensure random quote selection

        # Random quote from practicesuccess.txt
        file_path_notfailing_success = os.path.join(os.path.dirname(__file__), 'data/notfailingsuccess.txt')
        with open(file_path_notfailing_success, 'r') as file:
            notfailing_success_quotes = [line.strip() for line in file]
            quotetwo = random.choice(notfailing_success_quotes)  # Ensure random quote selection

        # Random quote from practiceencourage.txt
        file_path_notfailing_encourage = os.path.join(os.path.dirname(__file__), 'data/notfailingencourage.txt')
        with open(file_path_notfailing_encourage, 'r') as file:
            notfailing_encourage_quotes = [line.strip() for line in file]
            quotethree = random.choice(notfailing_encourage_quotes)  # Ensure random quote selection

    if current_user.deadlines: # This is for the practice button
        # Random quote from practice.txt
        file_path_deadlines = os.path.join(os.path.dirname(__file__), 'data/deadlinesstop.txt')
        with open(file_path_deadlines, 'r') as file:
            deadlines_quotes = [line.strip() for line in file]
            quote = random.choice(deadlines_quotes)  # Ensure random quote selection

        # Random quote from practicesuccess.txt
        file_path_deadlines_success = os.path.join(os.path.dirname(__file__), 'data/deadlinessuccess.txt')
        with open(file_path_deadlines_success, 'r') as file:
            deadlines_success_quotes = [line.strip() for line in file]
            quotetwo = random.choice(deadlines_success_quotes)  # Ensure random quote selection

        # Random quote from practiceencourage.txt
        file_path_deadlines_encourage = os.path.join(os.path.dirname(__file__), 'data/deadlinesencourage.txt')
        with open(file_path_deadlines_encourage, 'r') as file:
            deadlines_encourage_quotes = [line.strip() for line in file]
            quotethree = random.choice(deadlines_encourage_quotes)  # Ensure random quote selection

    if current_user.competition: # This is for the practice button
        # Random quote from practice.txt
        file_path_competition = os.path.join(os.path.dirname(__file__), 'data/competitionstop.txt')
        with open(file_path_competition, 'r') as file:
            competition_quotes = [line.strip() for line in file]
            quote = random.choice(competition_quotes)  # Ensure random quote selection

        # Random quote from practicesuccess.txt
        file_path_competition_success = os.path.join(os.path.dirname(__file__), 'data/competitionsuccess.txt')
        with open(file_path_competition_success, 'r') as file:
            competition_success_quotes = [line.strip() for line in file]
            quotetwo = random.choice(competition_success_quotes)  # Ensure random quote selection

        # Random quote from practiceencourage.txt
        file_path_competition_encourage = os.path.join(os.path.dirname(__file__), 'data/competitionencourage.txt')
        with open(file_path_competition_encourage, 'r') as file:
            competition_encourage_quotes = [line.strip() for line in file]
            quotethree = random.choice(competition_encourage_quotes)  # Ensure random quote selection

    if current_user.recognition: # This is for the practice button
        # Random quote from practice.txt
        file_path_recognition = os.path.join(os.path.dirname(__file__), 'data/recognitionstop.txt')
        with open(file_path_recognition, 'r') as file:
            recognition_quotes = [line.strip() for line in file]
            quote = random.choice(recognition_quotes)  # Ensure random quote selection

        # Random quote from practicesuccess.txt
        file_path_recognition_success = os.path.join(os.path.dirname(__file__), 'data/recognitionsuccess.txt')
        with open(file_path_recognition_success, 'r') as file:
            recognition_success_quotes = [line.strip() for line in file]
            quotetwo = random.choice(recognition_success_quotes)  # Ensure random quote selection

        # Random quote from practiceencourage.txt
        file_path_recognition_encourage = os.path.join(os.path.dirname(__file__), 'data/recognitionencourage.txt')
        with open(file_path_recognition_encourage, 'r') as file:
            recognition_encourage_quotes = [line.strip() for line in file]
            quotethree = random.choice(recognition_encourage_quotes)  # Ensure random quote selection

    if current_user.mixture: # This is for the practice button
        # Random quote from practice.txt
        file_path_mixture = os.path.join(os.path.dirname(__file__), 'data/mixturestop.txt')
        with open(file_path_mixture, 'r') as file:
            mixture_quotes = [line.strip() for line in file]
            quote = random.choice(mixture_quotes)  # Ensure random quote selection

        # Random quote from practicesuccess.txt
        file_path_mixture_success = os.path.join(os.path.dirname(__file__), 'data/mixturesuccess.txt')
        with open(file_path_mixture_success, 'r') as file:
            shopping_mixture_quotes = [line.strip() for line in file]
            quotetwo = random.choice(shopping_mixture_quotes)  # Ensure random quote selection

        # Random quote from practiceencourage.txt
        file_path_mixture_encourage = os.path.join(os.path.dirname(__file__), 'data/mixtureencourage.txt')
        with open(file_path_mixture_encourage, 'r') as file:
            mixture_encourage_quotes = [line.strip() for line in file]
            quotethree = random.choice(mixture_encourage_quotes)  # Ensure random quote selection

    if current_user.loveofsubject: # This is for the practice button
        # Random quote from practice.txt
        file_path_loveofsubject = os.path.join(os.path.dirname(__file__), 'data/loveofsubjectstop.txt')
        with open(file_path_loveofsubject, 'r') as file:
            loveofsubject_quotes = [line.strip() for line in file]
            quote = random.choice(loveofsubject_quotes)  # Ensure random quote selection

        # Random quote from practicesuccess.txt
        file_path_loveofsubject_success = os.path.join(os.path.dirname(__file__), 'data/loveofsubjectsuccess.txt')
        with open(file_path_loveofsubject_success, 'r') as file:
            loveofsubject_quotes = [line.strip() for line in file]
            quotetwo = random.choice(loveofsubject_quotes)  # Ensure random quote selection

        # Random quote from practiceencourage.txt
        file_path_loveofsubject_encourage = os.path.join(os.path.dirname(__file__), 'data/loveofsubjectencourage.txt')
        with open(file_path_loveofsubject_encourage, 'r') as file:
            loveofsubject_encourage_quotes = [line.strip() for line in file]
            quotethree = random.choice(loveofsubject_encourage_quotes)  # Ensure random quote selection

    if current_user.enjoyment: # This is for the practice button
        # Random quote from practice.txt
        file_path_enjoyment = os.path.join(os.path.dirname(__file__), 'data/enjoymentstop.txt')
        with open(file_path_enjoyment, 'r') as file:
            enjoyment_quotes = [line.strip() for line in file]
            quote = random.choice(enjoyment_quotes)  # Ensure random quote selection

        # Random quote from practicesuccess.txt
        file_path_enjoyment_success = os.path.join(os.path.dirname(__file__), 'data/enjoymentsuccess.txt')
        with open(file_path_enjoyment_success, 'r') as file:
            enjoyment_quotes = [line.strip() for line in file]
            quotetwo = random.choice(enjoyment_quotes)  # Ensure random quote selection

        # Random quote from practiceencourage.txt
        file_path_enjoyment_encourage = os.path.join(os.path.dirname(__file__), 'data/enjoymentencourage.txt')
        with open(file_path_enjoyment_encourage, 'r') as file:
           enjoyment_encourage_quotes = [line.strip() for line in file]
           quotethree = random.choice(enjoyment_encourage_quotes)  # Ensure random quote selection
    
    if current_user.selfmotivation: # This is for the practice button
        # Random quote from practice.txt
        file_path_selfmotivation = os.path.join(os.path.dirname(__file__), 'data/selfmotivationstop.txt')
        with open(file_path_selfmotivation, 'r') as file:
            selfmotivation_quotes = [line.strip() for line in file]
            quote = random.choice(selfmotivation_quotes)  # Ensure random quote selection

        # Random quote from practicesuccess.txt
        file_path_selfmotivation_success = os.path.join(os.path.dirname(__file__), 'data/selfmotivationsuccess.txt')
        with open(file_path_selfmotivation_success, 'r') as file:
            selfmotivation_mixture_quotes = [line.strip() for line in file]
            quotetwo = random.choice(selfmotivation_mixture_quotes)  # Ensure random quote selection

        # Random quote from practiceencourage.txt
        file_path_selfmotivation_encourage = os.path.join(os.path.dirname(__file__), 'data/selfmotivationencourage.txt')
        with open(file_path_selfmotivation_encourage, 'r') as file:
            selfmotivation_encourage_quotes = [line.strip() for line in file]
            quotethree = random.choice(selfmotivation_encourage_quotes)  # Ensure random quote selection

    if current_user.selflearning: # This is for the practice button
        # Random quote from practice.txt
        file_path_selflearning = os.path.join(os.path.dirname(__file__), 'data/selflearningstop.txt')
        with open(file_path_selflearning, 'r') as file:
            selflearning_quotes = [line.strip() for line in file]
            quote = random.choice(selflearning_quotes)  # Ensure random quote selection

        # Random quote from practicesuccess.txt
        file_path_selflearning_success = os.path.join(os.path.dirname(__file__), 'data/selflearningsuccess.txt')
        with open(file_path_selflearning_success, 'r') as file:
            selflearning_mixture_quotes = [line.strip() for line in file]
            quotetwo = random.choice(selflearning_mixture_quotes)  # Ensure random quote selection

        # Random quote from practiceencourage.txt
        file_path_selflearning_encourage = os.path.join(os.path.dirname(__file__), 'data/selflearningencourage.txt')
        with open(file_path_selflearning_encourage, 'r') as file:
            selflearning_encourage_quotes = [line.strip() for line in file]
            quotethree = random.choice(selflearning_encourage_quotes)  # Ensure random quote selection

    if current_user.satisfaction: # This is for the practice button
        # Random quote from practice.txt
        file_path_satisfaction = os.path.join(os.path.dirname(__file__), 'data/satisfactionstop.txt')
        with open(file_path_satisfaction, 'r') as file:
            satisfaction_quotes = [line.strip() for line in file]
            quote = random.choice(satisfaction_quotes)  # Ensure random quote selection

        # Random quote from practicesuccess.txt
        file_path_satisfaction_success = os.path.join(os.path.dirname(__file__), 'data/satisfactionsuccess.txt')
        with open(file_path_satisfaction_success, 'r') as file:
            satisfaction_mixture_quotes = [line.strip() for line in file]
            quotetwo = random.choice(satisfaction_mixture_quotes)  # Ensure random quote selection

        # Random quote from practiceencourage.txt
        file_path_satisfaction_encourage = os.path.join(os.path.dirname(__file__), 'data/satisfactionencourage.txt')
        with open(file_path_satisfaction_encourage, 'r') as file:
            satisfaction_encourage_quotes = [line.strip() for line in file]
            quotethree = random.choice(satisfaction_encourage_quotes)  # Ensure random quote selection
    
    if current_user.selfcompassion: # This is for the practice button
        # Random quote from practice.txt
        file_path_selfcompassion = os.path.join(os.path.dirname(__file__), 'data/selfcompassionstop.txt')
        with open(file_path_selfcompassion, 'r') as file:
            selfcompassion_quotes = [line.strip() for line in file]
            quote = random.choice(selfcompassion_quotes)  # Ensure random quote selection

        # Random quote from practicesuccess.txt
        file_path_selfcompassion_success = os.path.join(os.path.dirname(__file__), 'data/selfcompassionsuccess.txt')
        with open(file_path_selfcompassion_success, 'r') as file:
            selfcompassion_mixture_quotes = [line.strip() for line in file]
            quotetwo = random.choice(selfcompassion_mixture_quotes)  # Ensure random quote selection

        # Random quote from practiceencourage.txt
        file_path_selfcompassion_encourage = os.path.join(os.path.dirname(__file__), 'data/selfcompassionencourage.txt')
        with open(file_path_selfcompassion_encourage, 'r') as file:
            selfcompassion_encourage_quotes = [line.strip() for line in file]
            quotethree = random.choice(selfcompassion_encourage_quotes)  # Ensure random quote selection

    if current_user.mixture2: # This is for the practice button
        # Random quote from practice.txt
        file_path_mixture2 = os.path.join(os.path.dirname(__file__), 'data/mixture2stop.txt')
        with open(file_path_mixture2, 'r') as file:
            mixture2_quotes = [line.strip() for line in file]
            quote = random.choice(mixture2_quotes)  # Ensure random quote selection

        # Random quote from practicesuccess.txt
        file_path_mixture2_success = os.path.join(os.path.dirname(__file__), 'data/mixture2success.txt')
        with open(file_path_mixture2_success, 'r') as file:
            shopping_mixture2_quotes = [line.strip() for line in file]
            quotetwo = random.choice(shopping_mixture2_quotes)  # Ensure random quote selection

        # Random quote from practiceencourage.txt
        file_path_mixture2_encourage = os.path.join(os.path.dirname(__file__), 'data/mixture2encourage.txt')
        with open(file_path_mixture2_encourage, 'r') as file:
            mixture2_encourage_quotes = [line.strip() for line in file]
            quotethree = random.choice(mixture2_encourage_quotes)  # Ensure random quote selection

    return jsonify({'quote': quote, 'quotetwo': quotetwo, 'quotethree': quotethree})

if __name__ == '__main__':
    app.run(debug=True)

import hmac
from flask import Flask, render_template, url_for, flash, redirect, request, jsonify
from .forms import LoginForm, RegistrationForm, ToggleActiveForm
from .models import User
from . import app, db
from urllib.parse import urlsplit
from werkzeug.security import generate_password_hash, check_password_hash
from flask_login import login_user, current_user, logout_user, login_required
import random
import os

@app.route('/', methods=['GET'])
def home_page():
    if current_user.is_authenticated:
        return redirect(url_for('main_page'))
    return render_template('initialpage.html', login_form=LoginForm(), registration_form=RegistrationForm())

@app.route('/register', methods=['POST'])
def register():
    if current_user.is_authenticated:
        logout_user()
    form = RegistrationForm()
    if form.validate_on_submit():
        new_user = User(username=form.username.data, email=form.email.data,
                        password_hash=generate_password_hash(form.password.data))
        db.session.add(new_user)
        try:
            db.session.commit()
            login_user(new_user)  # Log in the user immediately after registration
            flash(f'Registration for {form.username.data} received', 'success')
            return jsonify({'message': f'Registration for {form.username.data} received', 'redirect': url_for('main_page')})
        except Exception as e:
            db.session.rollback()
            if User.query.filter_by(username=form.username.data).first():
                form.username.errors.append('This username is already taken. Please choose another')
            if User.query.filter_by(email=form.email.data).first():
                form.email.errors.append('This email address is already registered. Please choose another')
            flash(f'Registration failed', 'danger')
            return jsonify({'message': 'Registration failed', 'errors': form.errors}), 400
    else:
        flash('Invalid form submission', 'danger')
        return jsonify({'message': 'Invalid form submission', 'errors': form.errors}), 400

@app.route('/login', methods=['POST'])
def login():
    if current_user.is_authenticated:
        return redirect(url_for('main_page'))
    form = LoginForm()
    if form.validate_on_submit():
        user = User.query.filter_by(username=form.username.data).first()
        if user is None or not user.check_password(form.password.data):
            flash('Invalid username or password', 'danger')
            return jsonify({'message': 'Invalid username or password', 'redirect': url_for('home_page')})
        login_user(user, remember=form.remember.data)
        flash(f'Login for {form.username.data}', 'success')
        next_page = request.args.get('next')
        if not next_page or urlsplit(next_page).netloc != '':
            next_page = url_for('main_page')
        return jsonify({'message': f'Login for {form.username.data}', 'redirect': next_page})
    else:
        flash('Invalid form submission', 'danger')
        return jsonify({'message': 'Invalid form submission', 'errors': form.errors}), 400

@app.route('/main_page', methods=['GET'])
@login_required
def main_page():
    return render_template('main.html')

@app.route('/intro_page', methods=['GET', 'POST'])
@login_required
def intro_page():
    form = ToggleActiveForm()

    if form.validate_on_submit():
        if 'submit' in request.form:
            current_user.money = not current_user.money
            if current_user.money:
                current_user.practice = False  # Ensure practice is deactivated
        elif 'submit_practice' in request.form:
            current_user.practice = not current_user.practice
            if current_user.practice:
                current_user.money = False  # Ensure money is deactivated
        db.session.commit()
        flash('Your preference has been updated!', 'success')
        return redirect(url_for('intro_page'))

    return render_template('intro.html', form=form, money=current_user.money, practice=current_user.practice)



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

    if current_user.practice: # This is for the practice button
        # Random quote from practice.txt
        file_path_practice = os.path.join(os.path.dirname(__file__), 'data/practice.txt')
        with open(file_path_practice, 'r') as file:
            practice_quotes = [line.strip() for line in file]
            quote = random.choice(practice_quotes)  # Ensure random quote selection

        # Random quote from practicesuccess.txt
        file_path_practice_success = os.path.join(os.path.dirname(__file__), 'data/practicetwo.txt')
        with open(file_path_practice_success, 'r') as file:
            practice_success_quotes = [line.strip() for line in file]
            quotetwo = random.choice(practice_success_quotes)  # Ensure random quote selection

        # Random quote from practiceencourage.txt
        file_path_practice_encourage = os.path.join(os.path.dirname(__file__), 'data/practicethree.txt')
        with open(file_path_practice_encourage, 'r') as file:
            practice_encourage_quotes = [line.strip() for line in file]
            quotethree = random.choice(practice_encourage_quotes)  # Ensure random quote selection

    return jsonify({'quote': quote, 'quotetwo': quotetwo, 'quotethree': quotethree})

if __name__ == '__main__':
    app.run(debug=True)

import hmac
from flask import Flask, render_template, url_for, flash, redirect, request, jsonify
from .forms import LoginForm, RegistrationForm, ToggleActiveForm
from .models import User
from . import app, db
from urllib.parse import urlsplit
from werkzeug.security import generate_password_hash, check_password_hash
from flask_login import login_user, current_user, logout_user, login_required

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
        current_user.active = not current_user.active
        db.session.commit()
        flash('Your preference has been updated!', 'success')
        return redirect(url_for('intro_page'))
    return render_template('intro.html', form=form, active=current_user.active)



@app.route('/logout', methods=['GET'])
@login_required
def logout():
    logout_user()
    return redirect(url_for('home_page'))

if __name__ == '__main__':
    app.run(debug=True)

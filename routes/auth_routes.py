from flask import Blueprint, render_template, request, redirect, url_for, flash
from controllers.auth_controller import AuthController

auth_bp = Blueprint('auth', __name__)

@auth_bp.route('/register', methods=['GET', 'POST'])
def register():
    """User registration"""
    if AuthController.is_authenticated():
        return redirect(url_for('feed.index'))
    
    if request.method == 'POST':
        username = request.form.get('username')
        email = request.form.get('email')
        password = request.form.get('password')
        confirm_password = request.form.get('confirm_password')
        
        success, message = AuthController.register(username, email, password, confirm_password)
        
        if success:
            flash(message, 'success')
            return redirect(url_for('feed.index'))
        else:
            flash(message, 'error')
    
    return render_template('register.html')

@auth_bp.route('/login', methods=['GET', 'POST'])
def login():
    """User login"""
    if AuthController.is_authenticated():
        return redirect(url_for('feed.index'))
    
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        
        success, message = AuthController.login(username, password)
        
        if success:
            flash(message, 'success')
            return redirect(url_for('feed.index'))
        else:
            flash(message, 'error')
    
    return render_template('login.html')

@auth_bp.route('/logout')
def logout():
    """User logout"""
    success, message = AuthController.logout()
    flash(message, 'success')
    return redirect(url_for('feed.index'))
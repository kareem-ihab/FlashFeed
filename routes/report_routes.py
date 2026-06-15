from flask import Blueprint, render_template, request, redirect, url_for, flash
from functools import wraps
from config import Config
from controllers.auth_controller import AuthController
from controllers.report_controller import ReportController

report_bp = Blueprint('report', __name__)

def login_required(f):
    """Decorator to require login"""
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if not AuthController.is_authenticated():
            flash('Please login to access this page', 'error')
            return redirect(url_for('auth.login'))
        return f(*args, **kwargs)
    return decorated_function

@report_bp.route('/post/<int:post_id>/report', methods=['GET', 'POST'])
@login_required
def report_post(post_id):
    """Report a post"""
    if request.method == 'POST':
        reason = request.form.get('reason')
        details = request.form.get('details', '')
        
        success, message = ReportController.create_report(post_id, reason, details)
        
        if success:
            flash(message, 'success')
            return redirect(url_for('feed.index'))
        else:
            flash(message, 'error')
    
    return render_template('report_form.html', 
                         post_id=post_id,
                         reasons=Config.REPORT_REASONS,
                         user=AuthController.get_current_user())
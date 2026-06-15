from flask import Blueprint, render_template, request, redirect, url_for, flash
from functools import wraps
from controllers.auth_controller import AuthController
from controllers.admin_controller import AdminController

admin_bp = Blueprint('admin', __name__, url_prefix='/admin')

def admin_required(f):
    """Decorator to require admin access"""
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if not AuthController.is_authenticated():
            flash('Please login as admin', 'error')
            return redirect(url_for('auth.login'))
        if not AuthController.is_admin():
            flash('Admin access required', 'error')
            return redirect(url_for('feed.index'))
        return f(*args, **kwargs)
    return decorated_function

@admin_bp.route('/')
@admin_required
def admin_panel():
    """Admin dashboard"""
    success, msg, stats = AdminController.get_dashboard_stats()
    
    return render_template('admin/admin_panel.html',
                         stats=stats,
                         user=AuthController.get_current_user())

@admin_bp.route('/reports')
@admin_required
def admin_reports():
    """View all reports"""
    status = request.args.get('status', 'open')
    success, msg, reports = AdminController.get_reports(status)
    
    return render_template('admin/reports.html',
                         reports=reports,
                         current_status=status,
                         user=AuthController.get_current_user())

@admin_bp.route('/report/<int:report_id>/dismiss', methods=['POST'])
@admin_required
def dismiss_report(report_id):
    """Dismiss a report"""
    success, message = AdminController.dismiss_report(report_id)
    flash(message, 'success' if success else 'error')
    return redirect(url_for('admin.admin_reports'))

@admin_bp.route('/report/<int:report_id>/remove', methods=['POST'])
@admin_required
def remove_reported_post(report_id):
    """Remove post associated with report"""
    success, message = AdminController.remove_reported_post(report_id)
    flash(message, 'success' if success else 'error')
    return redirect(url_for('admin.admin_reports'))

@admin_bp.route('/post/<int:post_id>/respond', methods=['POST'])
@admin_required
def respond_to_post(post_id):
    """Admin responds to a post"""
    content = request.form.get('content')
    
    success, message = AdminController.respond_to_post(post_id, content)
    flash(message, 'success' if success else 'error')
    
    return redirect(request.referrer or url_for('feed.index'))

@admin_bp.route('/post/<int:post_id>/resolve', methods=['POST'])
@admin_required
def mark_resolved(post_id):
    """Mark post as resolved"""
    success, message = AdminController.mark_post_resolved(post_id)
    flash(message, 'success' if success else 'error')
    
    return redirect(request.referrer or url_for('feed.index'))

@admin_bp.route('/post/<int:post_id>/activate', methods=['POST'])
@admin_required
def mark_active(post_id):
    """Mark post as active"""
    success, message = AdminController.mark_post_active(post_id)
    flash(message, 'success' if success else 'error')
    
    return redirect(request.referrer or url_for('admin.admin_reports'))

@admin_bp.route('/users')
@admin_required
def admin_users():
    """View all users"""
    success, msg, users = AdminController.get_all_users()
    
    return render_template('admin/users.html',
                         users=users,
                         user=AuthController.get_current_user())
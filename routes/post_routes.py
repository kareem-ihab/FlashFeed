from flask import Blueprint, render_template, request, redirect, url_for, flash
from functools import wraps
from config import Config
from controllers.auth_controller import AuthController
from controllers.post_controller import PostController

post_bp = Blueprint('post', __name__)

def login_required(f):
    """Decorator to require login"""
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if not AuthController.is_authenticated():
            flash('Please login to access this page', 'error')
            return redirect(url_for('auth.login'))
        return f(*args, **kwargs)
    return decorated_function

@post_bp.route('/post/new', methods=['GET', 'POST'])
@login_required
def create_post():
    """Create new post"""
    if request.method == 'POST':
        content = request.form.get('content')
        category = request.form.get('category')
        
        success, message = PostController.create_post(content, category)
        
        if success:
            flash(message, 'success')
            return redirect(url_for('feed.index'))
        else:
            flash(message, 'error')
    
    return render_template('post_form.html', 
                         categories=Config.CATEGORIES,
                         user=AuthController.get_current_user())

@post_bp.route('/post/<int:post_id>/upvote')
@login_required
def upvote_post(post_id):
    """Toggle upvote on post"""
    success, message = PostController.upvote_post(post_id)
    flash(message, 'success' if success else 'error')
    
    return redirect(request.referrer or url_for('feed.index'))
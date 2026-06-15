from flask import Blueprint, render_template, redirect, url_for, flash
from functools import wraps
from controllers.auth_controller import AuthController
from controllers.post_controller import PostController

profile_bp = Blueprint('profile', __name__)

def login_required(f):
    """Decorator to require login"""
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if not AuthController.is_authenticated():
            flash('Please login to access this page', 'error')
            return redirect(url_for('auth.login'))
        return f(*args, **kwargs)
    return decorated_function

@profile_bp.route('/profile')
@login_required
def profile():
    """User profile page"""
    user = AuthController.get_current_user()
    user_posts, upvoted_posts = PostController.get_user_activity(user['user_id'])
    
    return render_template('profile.html',
                         user=user,
                         user_posts=user_posts,
                         upvoted_posts=upvoted_posts)
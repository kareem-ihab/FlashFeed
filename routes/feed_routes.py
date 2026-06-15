from flask import Blueprint, render_template, request
from config import Config
from models.response_model import ResponseModel
from controllers.auth_controller import AuthController
from controllers.post_controller import PostController

feed_bp = Blueprint('feed', __name__)

@feed_bp.route('/')
def index():
    """Main feed page"""
    category = request.args.get('category', 'all')
    sort = request.args.get('sort', 'newest')
    
    posts = PostController.get_feed(category, sort)
    
    # Get admin responses for each post
    for post in posts:
        post['responses'] = ResponseModel.get_responses_by_post(post['post_id'])
    
    return render_template('index.html', 
                         posts=posts, 
                         current_category=category,
                         categories=Config.CATEGORIES,
                         user=AuthController.get_current_user())
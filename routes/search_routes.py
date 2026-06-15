from flask import Blueprint, render_template, request
from config import Config
from models.response_model import ResponseModel
from controllers.auth_controller import AuthController
from controllers.search_controller import SearchController

search_bp = Blueprint('search', __name__)

@search_bp.route('/search')
def search():
    """Search posts"""
    query = request.args.get('q', '')
    category = request.args.get('category', 'all')
    
    if query:
        posts = SearchController.search(query, category)
    else:
        posts = []
    
    # Get admin responses for each post
    for post in posts:
        post['responses'] = ResponseModel.get_responses_by_post(post['post_id'])
    
    return render_template('search.html', 
                         posts=posts,
                         query=query,
                         category=category,
                         categories=Config.CATEGORIES,
                         user=AuthController.get_current_user())
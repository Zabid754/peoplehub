from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.
POSTS = [
    {
        'id': 1,
        'title': 'Welcome to PeopleHub',
        'content': 'This is our first post on this amazing blog platform!',
        'author': 'Admin'
    },
    {
        'id': 2,
        'title': 'Learning Django FBVs',
        'content': 'Function Based Views are easy to understand and very explicit.',
        'author': 'Zabid'
    }
]

# 1. Home Page View (List all posts)
def home(request):
    context = {
        'all_posts': POSTS,
        'site_name': 'PeopleHub'
    }
    return render(request, 'posts/home.html', context)

# 2. Detail Page View (Show one specific post)
def post_detail(request, post_id):
    # Find the post with the matching ID
    selected_post = next((post for post in POSTS if post['id'] == post_id), None)
    
    context = {
        'post': selected_post
    }
    return render(request, 'posts/post_detail.html', context)
from django.urls import path
from . import views

# urlpatterns = [
#      path('helloworld/', views.helloWorld)
# ]

urlpatterns = [
    path('', views.home, name='home'),
    path('post/<int:post_id>/', views.post_detail, name='detail'),
]
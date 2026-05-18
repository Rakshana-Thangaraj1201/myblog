from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('create/', views.create_post, name='create_post'),
    path('like/<int:post_id>/', views.like_post),
    path('comment/<int:post_id>/', views.add_comment),
    path('edit/<int:post_id>/', views.edit_post),
    path('delete/<int:post_id>/', views.delete_post),
]
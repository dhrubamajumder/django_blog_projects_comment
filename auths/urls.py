from django.contrib import admin
from django.urls import path
from .import views

urlpatterns = [
    path('index/', views.index ,name='index'),
    path('tweet/', views.tweet_list, name='tweet_list'),
    path('create/', views.tweet_create, name='create'),
    path('<int:tweet_id>/edit/', views.tweet_edit, name='tweet_edit'),
    path('<int:tweet_id>/delete/', views.tweet_delete, name='tweet_delete'),
    path('', views.registration_view, name='register'),
    path('login/', views.login_view, name='login'),
    path("comment/<int:id>/edit/", views.comment_edit, name="comment_edit"),
    path("comment/<int:id>/delete/", views.comment_delete, name="comment_delete"),

]




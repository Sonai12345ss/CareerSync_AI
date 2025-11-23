from django.contrib import admin
from django.urls import path
from . import views
from django.contrib.auth import views as auth_views

urlpatterns = [
    path('', views.index, name='index'),
    path('signup/', views.signup_view, name='signup'),
    path('login/', views.login_view, name='login'),
    path('fitfiender/', views.fitfiender, name='fitfiender'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('recommendation/', views.recommendation, name='recommendation'),
    path('settings/', views.settings, name='settings'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    path('password_reset_form', views.password_reset_request, name='password_reset_form') ,
    path('content/', views.content, name='content')
]
from django.urls import path
from . import views

urlpatterns = [
    # API endpoints
    path('api/register/', views.register_user, name='api_register'),
    path('api/login/', views.login_user, name='api_login'),

    # Template views
    path('register/', views.register_view, name='register'),
    path('login/', views.login_view, name='login'),
    path('profile/', views.profile_view, name='profile'),
    path('logout/', views.logout_view, name='logout'),
]
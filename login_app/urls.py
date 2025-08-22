from django.urls import path
from . import views


app_name = 'login_app'

urlpatterns = [
    path('singup/', views.sign_up, name='sign_up'),
    path('login/', views.login_page, name='login'),
    path('logout/', views.logout_user, name='logout'),
    path('profile/', views.profile, name='profile'),
    path('profile_change/', views.user_change, name='profile_change'),
    path('password_change/', views.change_password, name='password_change'), 
    path('change_profile_pic/', views.user_profile_pic, name='user_profile_pic'),
    path('add_new_profile_pic/', views.change_profile_pic, name='new_profile_pic'),
]

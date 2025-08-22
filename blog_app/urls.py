from django.urls import path
from blog_app import views

app_name = 'blog_app'
urlpatterns = [
    path('', views.BlogList.as_view(), name='blog_list'),
    path("write/", views.CreateBlog.as_view(), name="create_blog"),
    path('blog_details/<slug:slug>/', views.blog_details, name='blog_details' ),
    path('liked/<pk>/', views.liked, name='liked_post'),
    path('unliked/<pk>/', views.unliked, name='unliked_post'),
    path('my_blogs/', views.MyBlog.as_view(), name="my_blogs"),
    path('edit_blog/<int:pk>/', views.UpdateBlog.as_view(), name='edit_blog'),
]

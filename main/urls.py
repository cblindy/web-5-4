from django.urls import path
from . import views

app_name = 'main'

urlpatterns = [
	path('', views.index, name='index'),
	path('about/', views.about, name='about'),
	path('time/', views.time_view, name='time'),
	path('user/<int:user_id>/', views.user_profile, name='user'),
	path('blog/', views.blog, name='blog'),
	path('blog/post/<int:post_id>/', views.blog_post, name='blog_post'),
]

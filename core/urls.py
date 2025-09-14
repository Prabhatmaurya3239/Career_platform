from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('signup/', views.signup, name='signup'),
    path('login/', auth_views.LoginView.as_view(template_name='login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    path('student-dashboard/', views.student_dashboard, name='student_dashboard'),
    path('aptitude-test/', views.aptitude_test, name='aptitude_test'),
    path('result/', views.result, name='result'),
    path('college-finder/', views.college_finder, name='college_finder'),
    path('workshops/', views.workshops, name='workshops'),
    path('parent-dashboard/', views.parent_dashboard, name='parent_dashboard'),
    path('chatbot/', views.chatbot, name='chatbot'),
    path('api/chatbot/', views.chatbot_api, name='chatbot_api'),
]
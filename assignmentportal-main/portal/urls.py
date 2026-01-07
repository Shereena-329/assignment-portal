from django.urls import path
from . import views

urlpatterns = [
    # Auth
    path('', views.home, name='home'),
    path('signup/', views.signup_view, name='signup'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),

    # Student Routes
    path('student-dashboard/', views.student_dashboard, name='student_dashboard'),
    path('submit/<int:task_id>/', views.submit_assignment, name='submit_assignment'),
    
    # Teacher Routes
    path('teacher-dashboard/', views.teacher_dashboard, name='teacher_dashboard'),
    path('create-task/', views.create_task, name='create_task'),
    path('update-assignment/<int:id>/', views.update_assignment, name='update_assignment'),
]
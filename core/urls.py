from django.urls import path
from . import views
from django.contrib.auth import views as auth_views
from .views import profile

urlpatterns = [
    path('', views.home_view, name='home'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('register/', views.register_view, name='register'),
    path('feedback/<int:plan_id>/', views.submit_feedback, name='submit_feedback'),
    path('my-feedback/', views.feedback_list, name='feedback_list'),
    
     # New: Leadership Decision Pages
    path('decisions/', views.decision_list, name='decision_list'),
    path('decision/<int:decision_id>/', views.decision_detail, name='decision_detail'),
     # Admin Feedback Reply
    path('reply/feedback/<int:feedback_id>/', views.reply_feedback, name='reply_feedback'),
    
    # Leadership Decision
    path('plan/<int:plan_id>/decision/', views.plan_detail, name='plan_detail'),
    
    # User Problems
    path('post/problem/', views.post_problem, name='post_problem'),
    path('problems/', views.problem_feed, name='problem_feed'),
    path('like/problem/<int:problem_id>/', views.toggle_like, name='toggle_like'),
    
        # Feedback List
    path('my-feedback/', views.feedback_list, name='feedback_list'),
    
    # Popular Problems
    path('problems/', views.problem_feed, name='problem_feed'),
    path('post/problem/', views.post_problem, name='post_problem'),
    
    path('password-reset/', auth_views.PasswordResetView.as_view(template_name='registration/password_reset_form.html'), name='password_reset'),
    path('password-reset/done/', auth_views.PasswordResetDoneView.as_view(template_name='registration/password_reset_done.html'), name='password_reset_done'),
    path('reset/<uidb64>/<token>/', auth_views.PasswordResetConfirmView.as_view(template_name='registration/password_reset_confirm.html'), name='password_reset_confirm'),
    path('reset/done/', auth_views.PasswordResetCompleteView.as_view(template_name='registration/password_reset_complete.html'), name='password_reset_complete'),
    path('profile/', profile, name='profile'),

   
]
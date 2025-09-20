# core django
from django.urls import path, reverse_lazy
from django.contrib.auth.views import LoginView
# project
from .views import register
from expense_manager.views import LogoutViewAllowGet  # Make sure this line works

urlpatterns = [
    path(
        'login/',
        LoginView.as_view(
            template_name='accounts/login.html',
            redirect_authenticated_user=True
        ),
        name='login'
    ),
    path(
        'logout/',
        LogoutViewAllowGet.as_view(
            next_page=reverse_lazy('accounts:login')
        ),
        name='logout'
    ),
    path('register/', register, name='register'),
]

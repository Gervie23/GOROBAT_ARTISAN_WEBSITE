from django.urls import path
from django.contrib.auth import views as auth_views
from .views import SigUp  # your class-based signup view

urlpatterns = [
    # Signup page (class-based view)
    path('signup/', SigUp.as_view(), name='signup'),

    # Login page (built-in auth view)
    path('login/', auth_views.LoginView.as_view(
        template_name='app/login.html',      # your login template
        redirect_authenticated_user=True,
        next_page='home'                     # redirect after login
    ), name='login'),

    # Logout page (built-in auth view)
    path('logout/', auth_views.LogoutView.as_view(next_page='home'), name='logout'),
]

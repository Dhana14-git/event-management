from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("register/", views.register_view, name="register"),
    path("login/", views.login_view, name="login"),
    path("logout/", views.logout_view, name="logout"),
    path("my-quotes/", views.my_quotes, name="my_quotes"),
    path("update/<int:pk>/", views.update_quote, name="update_quote"),
    path("delete/<int:pk>/", views.delete_quote, name="delete_quote"),
    path("send-enquiry/", views.send_enquiry, name="send_enquiry"),



]

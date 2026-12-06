from django.urls import path
from . import views

urlpatterns = [path("", views.home, name="home"),
               path("history/", views.history, name ="history"),
                path("signup/", views.signup, name="signup"),
                path("dashboard/",views.dashboard, name ="dashboard"),
                path("send/",views.send, name ="send"),
                path("wallets/<int:pk>/statement/", views.statement, name="statement"),]
from django.urls import path
from . import views

urlpatterns = [
    path('', views.index_view, name='index'),
    path('login/', views.login_view, name='login'),
    path('register/', views.register_view, name='register'),
    path('dashboard/', views.dashboard_view, name='busdashboard'),
    path('searchbus/', views.search_bus_view, name='searchbus'),
    path('logout/', views.logout_view, name='logout'),  
    path('reset/', views.reset_view, name='reset'),
    path('newpass/', views.newpass_view, name='newpass'),
]

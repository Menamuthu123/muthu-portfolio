from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('academics/', views.academics, name='academics'),
    path('cca/', views.cca, name='cca'),
    path('leadership/', views.leadership, name='leadership'),
    path('via/', views.via, name='via'),
    path('internships/', views.internships, name='internships'),
    path('peer-support-leader', views.peer_support_leader, name='peer_support_leader'),
    path('contact/', views.contact, name='contact'),
]
from django.urls import path

from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('cadastro/', views.cadastro_view, name='cadastro'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('destinos/<str:nivel>/', views.destinos_por_nivel, name='destinos_por_nivel'),
    path('cidade/<int:city_id>/', views.acessar_city, name='acessar_city'),
    path("programar-roteiro/", views.programar_roteiro, name="programar_roteiro"),
    path('roteiro/<int:roteiro_id>/', views.detalhar_roteiro, name='detalhar_roteiro'),
    path('meus-roteiros/', views.meus_roteiros, name='meus_roteiros'),
]  

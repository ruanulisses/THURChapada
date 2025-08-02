from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='blog'),
  
    path('add_cidades/', views.add_cidades, name='add_cidades'),
    path('add_hotel/<int:city_id>/', views.add_hotel, name='add_hotel'),
    path('add_ponto_turistico/<int:city_id>/', views.add_ponto_turistico, name='add_ponto_turistico'),
    path('add_imagem/<int:city_id>/', views.add_imagem, name='add_imagem'),
    path('add_slider/', views.add_imagem_slider, name='add_imagem_slider'),
    path('editar/<int:pont_id>/', views.edit_ponto_turistico, name='edit_ponto_turistico'),
    path('cidade/<int:city_id>/', views.cidade, name='cidade'),
    path('edit_cidade/<int:city_id>/',views.edit_cidade, name='edit_cidade'),
    path('deletar_imagem/<int:post_id>/',views.del_imagem, name='del_imagem'),
    path('slides/',views.slides, name='slides'),
    # path('del_postagem/<int:post_id>/',views.del_postagem, name='del_postagem'),
    # path('comentarios/<int:post_id>/',views.comentarios, name='comentarios')
]

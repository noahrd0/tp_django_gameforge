from django.urls import path
from . import views

app_name = 'games'

urlpatterns = [
    path('', views.home, name='home'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('create/', views.create_game, name='create'),
    path('explore/', views.explore, name='explore'),
    path('favorites/', views.favorites, name='favorites'),
    path('<int:pk>/', views.game_detail, name='detail'),
    path('<int:pk>/favorite/', views.toggle_favorite, name='toggle_favorite'),
    path('<int:pk>/toggle-visibility/', views.toggle_visibility, name='toggle_visibility'),
    path('<int:pk>/delete/', views.delete_game, name='delete'),
]


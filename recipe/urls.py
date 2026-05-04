from django.urls import path
from .import views

urlpatterns = [
    path('recipe/<int:id>/', views.recipe_detail, name='recipe_detail'),
    path('', views.home, name='home'),
    path('recipe/add/', views.add_recipe, name='add_recipe'),
    path('recipe/edit/<int:pk>/', views.edit_recipe, name='edit_recipe'),
    path('recipe/delete/<int:pk>/', views.delete_recipe, name='delete_recipe'),
    path("login/", views.login_view, name="login"),
    path("register/", views.register_view, name="register"),
    path("logout/", views.logout_view, name="logout"),
    path('recipes-by-date/', views.recipes_by_date, name='recipes_by_date'),
    path('recipes-by-name/', views.recipes_by_name, name='recipes_by_name'),
]

from django.urls import path
from . import views

app_name = 'catalogo'  # Namespace para reversibilidad

urlpatterns = [
    # FBV - Página principal
    path('', views.home, name='home'),

    # CBV - Catálogo completo (ListView)
    path('catalogo/', views.ProductoListView.as_view(), name='catalogo'),

    # FBV - Filtro por categoría
    path('categoria/<int:cat_id>/', views.producto_por_categoria, name='por_categoria'),
]

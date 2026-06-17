from django.shortcuts import render
from django.http import HttpResponse
from django.views.generic import ListView
from .models import Producto, Categoria


# ── FBV: Vista basada en función ──────────────────────────────────────────────
def home(request):
    """Vista principal - Function-Based View (FBV)."""
    total_productos = Producto.objects.filter(disponible=True).count()
    total_categorias = Categoria.objects.count()
    productos_destacados = Producto.objects.filter(disponible=True)[:3]

    contexto = {
        'titulo': 'Tienda UNCP',
        'total_productos': total_productos,
        'total_categorias': total_categorias,
        'productos_destacados': productos_destacados,
    }
    return render(request, 'catalogo/home.html', contexto)


# ── CBV: Vista basada en clase ────────────────────────────────────────────────
class ProductoListView(ListView):
    """Catálogo de productos - Class-Based View (CBV) con ListView."""
    model = Producto
    template_name = 'catalogo/catalogo.html'
    context_object_name = 'productos'
    paginate_by = 6

    def get_queryset(self):
        """Filtra solo productos disponibles."""
        return Producto.objects.filter(disponible=True).select_related('categoria')

    def get_context_data(self, **kwargs):
        """Agrega contexto extra a la plantilla."""
        context = super().get_context_data(**kwargs)
        context['titulo'] = 'Catálogo de Productos'
        context['categorias'] = Categoria.objects.all()
        return context


# ── Vista de detalle (FBV extra) ──────────────────────────────────────────────
def producto_por_categoria(request, cat_id):
    """Filtra productos por categoría usando ORM filter()."""
    categoria = Categoria.objects.get(pk=cat_id)
    productos = Producto.objects.filter(categoria=categoria, disponible=True)
    return render(request, 'catalogo/catalogo.html', {
        'titulo': f'Categoría: {categoria.nombre}',
        'productos': productos,
        'categorias': Categoria.objects.all(),
    })

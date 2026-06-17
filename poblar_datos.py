"""Script para poblar la BD con datos de prueba usando el ORM de Django."""
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'tienda_project.settings')
django.setup()

from catalogo.models import Categoria, Producto
from decimal import Decimal

# ── Crear categorías ──────────────────────────────────────────────────────────
cats = ['Electrónica', 'Ropa', 'Alimentos', 'Libros', 'Deportes']
categorias = {}
for nombre in cats:
    cat, creada = Categoria.objects.get_or_create(nombre=nombre)
    categorias[nombre] = cat
    print(f"{'✅ Creada' if creada else '⏩ Existe'}: Categoría {nombre}")

# ── Crear productos con objects.get_or_create() ───────────────────────────────
productos_data = [
    ('Laptop HP 15"',       'Procesador Intel Core i5, 8GB RAM, SSD 256GB',  2850.00, 10, 'Electrónica'),
    ('Smartphone Samsung',  'Galaxy A54, pantalla AMOLED 6.4", 128GB',        1450.00,  8, 'Electrónica'),
    ('Auriculares JBL',     'Bluetooth 5.0, batería 40h, plegables',           280.00, 25, 'Electrónica'),
    ('Polo Universitario',  'Algodón 100%, logo UNCP bordado, tallas S-XL',    45.00, 50, 'Ropa'),
    ('Zapatillas Running',  'Suela antideslizante, transpirable, talla 38-44', 210.00, 30, 'Deportes'),
    ('Casaca Deportiva',    'Material impermeable, cremallera YKK',            180.00, 20, 'Ropa'),
    ('Python para todos',   'Aprende Python desde cero, 3ra edición 2024',      65.00, 15, 'Libros'),
    ('Django en Acción',    'Desarrollo web con Django 5.x, ejercicios prácticos', 75.00, 12, 'Libros'),
    ('Arroz Costeño 5kg',   'Arroz extra, grano largo, seleccionado',           28.50, 80, 'Alimentos'),
    ('Aceite Vegetal 1L',   'Aceite de soya refinado, envasado en PET',          9.90, 60, 'Alimentos'),
    ('Pelota de Fútbol',    'Cuero sintético, tamaño 5, FIFA aprobada',          95.00,  5, 'Deportes'),
    ('Teclado Mecánico',    'Switch Red, retroiluminado RGB, USB-C',            350.00,  0, 'Electrónica'),  # Sin stock
]

for nombre, desc, precio, stock, cat_nombre in productos_data:
    prod, creado = Producto.objects.get_or_create(
        nombre=nombre,
        defaults={
            'descripcion': desc,
            'precio': Decimal(str(precio)),
            'stock': stock,
            'categoria': categorias[cat_nombre],
            'disponible': True,
        }
    )
    print(f"{'✅ Creado' if creado else '⏩ Existe'}: {prod}")

# ── Demostración de QuerySets ──────────────────────────────────────────────────
print("\n── objects.all() ──────────────────────────────────")
todos = Producto.objects.all()
print(f"Total productos: {todos.count()}")

print("\n── filter(disponible=True) ─────────────────────────")
disponibles = Producto.objects.filter(disponible=True)
print(f"Disponibles: {disponibles.count()}")

print("\n── filter(categoria__nombre='Electrónica') ─────────")
electro = Producto.objects.filter(categoria__nombre='Electrónica')
for p in electro:
    print(f"  · {p.nombre} — S/. {p.precio}")

print("\n── filter(precio__lte=100) ─────────────────────────")
economicos = Producto.objects.filter(precio__lte=100).order_by('precio')
for p in economicos:
    print(f"  · {p.nombre} — S/. {p.precio}")

print("\n✅ Base de datos poblada correctamente.")

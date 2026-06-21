from biblioteca.models import Libro
from django.db.models import Count
from django.db import connection


# 1. Recuperación de registros

# Recupera todos los libros registrados.
todos_los_libros = Libro.objects.all()
print("Todos los libros:")
for libro in todos_los_libros:
    print(libro.titulo, "-", libro.autor)


# Recupera solo los libros cuyo autor sea Gabriel García Márquez.
libros_garcia = Libro.objects.filter(autor="Gabriel García Márquez")
print("\nLibros de Gabriel García Márquez:")
for libro in libros_garcia:
    print(libro.titulo)


# Recupera los libros que tienen más de 200 páginas.
libros_mas_200 = Libro.objects.filter(paginas__gt=200)
print("\nLibros con más de 200 páginas:")
for libro in libros_mas_200:
    print(libro.titulo, "-", libro.paginas)


# 2. Filtros y exclusiones

# Muestra solo los libros disponibles.
libros_disponibles = Libro.objects.filter(disponible=True)
print("\nLibros disponibles:")
for libro in libros_disponibles:
    print(libro.titulo)


# Excluye todos los libros que tengan menos de 100 páginas.
libros_100_o_mas = Libro.objects.exclude(paginas__lt=100)
print("\nLibros con 100 o más páginas:")
for libro in libros_100_o_mas:
    print(libro.titulo, "-", libro.paginas)


# 3. Consultas personalizadas con SQL

# Consulta SQL directa usando raw() para obtener libros ordenados por título.
libros_ordenados = Libro.objects.raw(
    "SELECT * FROM biblioteca_libro ORDER BY titulo"
)
print("\nLibros ordenados por título usando raw():")
for libro in libros_ordenados:
    print(libro.titulo, "-", libro.autor)


# Consulta personalizada usando connection.cursor().
# Cuenta cuántos libros existen por cada autor.
with connection.cursor() as cursor:
    cursor.execute("""
        SELECT autor, COUNT(*)
        FROM biblioteca_libro
        GROUP BY autor
    """)
    resultados = cursor.fetchall()

print("\nCantidad de libros por autor usando cursor:")
for autor, cantidad in resultados:
    print(autor, "-", cantidad)


# 4. Campos específicos y anotaciones

# Recupera solo los títulos de todos los libros usando values().
titulos = Libro.objects.values("titulo")
print("\nTítulos de todos los libros:")
for libro in titulos:
    print(libro["titulo"])


# Usa annotate() para contar cuántos libros hay por autor.
conteo_por_autor = Libro.objects.values("autor").annotate(
    total_libros=Count("id")
)

print("\nCantidad de libros por autor usando annotate():")
for registro in conteo_por_autor:
    print(registro["autor"], "-", registro["total_libros"])
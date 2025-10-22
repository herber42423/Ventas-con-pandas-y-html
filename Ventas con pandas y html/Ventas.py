import pandas as pd
import matplotlib.pyplot as plt

datos = {
    'Producto': ['Impresora', 'Teclado Mecánico', 'Mouse Inalámbrico', 'Monitor LED', 'Router WiFi'],
    'Ventas': [180, 240, 320, 150, 210],
    'Precio': [120, 85, 60, 200, 95]
}

df = pd.DataFrame(datos)

html_tabla = df.to_html(index=False, classes='tabla-ventas', border=0)
estadisticas = df.describe().to_html(classes='tabla-estadisticas', border=0)

plt.figure(figsize=(8,5))
plt.bar(df['Producto'], df['Ventas'], color='#007bff', edgecolor='black')
plt.title('Ventas por Producto (2025)', fontsize=14, color='#333')
plt.xlabel('Producto')
plt.ylabel('Ventas')
plt.xticks(rotation=25)
plt.grid(axis='y', linestyle='--', alpha=0.6)
plt.tight_layout()
plt.savefig("grafica_ventas.png", dpi=120)
plt.close()

html = f"""
<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <title>Ejercicio 1: Datos de Ventas</title>
    <link rel="stylesheet" href="estilos.css">
</head>
<body>
    <div class="contenedor">
        <h1>📊 Reporte de Ventas</h1>
        <h2>Tabla de Datos</h2>
        {html_tabla}

        <h2>📈 Estadísticas Descriptivas</h2>
        {estadisticas}

        <h2>Gráfica de Ventas</h2>
        <img src="grafica_ventas.png" alt="Gráfica de Ventas">
    </div>
</body>
</html>
"""
with open("tabla.html", "w", encoding="utf-8") as f:
    f.write(html)

print(" Archivo 'tabla.html' creado ")

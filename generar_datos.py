import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random
import os

# Crear carpeta data si no existe
os.makedirs('data', exist_ok=True)

# Configuración
np.random.seed(42)
n_rows = 15000  # Suficientes para que el dashboard se vea real

# --- Generar fechas con formatos mezclados ---
start_date = datetime(2023, 1, 1)
end_date = datetime(2024, 12, 31)
date_range = [start_date + timedelta(days=random.randint(0, (end_date-start_date).days)) for _ in range(n_rows)]
# Mezclar formatos: 70% YYYY-MM-DD, 30% DD/MM/YYYY
fechas = []
for d in date_range:
    if random.random() < 0.7:
        fechas.append(d.strftime('%Y-%m-%d'))
    else:
        fechas.append(d.strftime('%d/%m/%Y'))

# --- Productos (simulando marcas de Mondelēz) ---
productos = [
    {'id':1, 'nombre':'Oreo', 'categoria':'Galletas'},
    {'id':2, 'nombre':'Milka', 'categoria':'Chocolates'},
    {'id':3, 'nombre':'Cadbury', 'categoria':'Chocolates'},
    {'id':4, 'nombre':'BelVita', 'categoria':'Galletas'},
    {'id':5, 'nombre':'Toblerone', 'categoria':'Chocolates'},
    {'id':6, 'nombre':'Club Social', 'categoria':'Galletas'},
    {'id':7, 'nombre':'Hall\'s', 'categoria':'Caramelos'}
]

# --- Tiendas y canales ---
tiendas = list(range(1, 31))  # 30 tiendas
canales = ['Supermercado A', 'Supermercado B', 'Supermercado C', 'Conveniencia', 'Mayorista']

# --- Promociones con texto libre desordenado ---
promo_templates = [
    '2x1', '2X1', '2 x 1', '2x1', 
    'Descuento 20%', '20% off', '20% de descuento', '20%', 
    'Lleva 3 paga 2', '3x2', '3 por 2', 
    'Sin promo', 'NULL', 'Sin Promocion', '', 
    'Combo Oreo + Milka', 'Pack familiar', 'Descuento especial'
]

# Generar lista de productos y asignar promociones
prod_ids = []
prod_nombres = []
prod_categorias = []
tiendas_asignadas = []
canales_asignados = []
unidades = []
precios = []
promos = []

for _ in range(n_rows):
    p = random.choice(productos)
    prod_ids.append(p['id'])
    prod_nombres.append(p['nombre'])
    prod_categorias.append(p['categoria'])
    tiendas_asignadas.append(random.choice(tiendas))
    canales_asignados.append(random.choice(canales))
    unidades.append(random.randint(1, 100))
    # Precio base según producto (simulación)
    if p['categoria'] == 'Chocolates':
        precio_base = random.uniform(2.5, 8.0)
    else:
        precio_base = random.uniform(1.0, 4.5)
    precios.append(precio_base)
    promos.append(random.choice(promo_templates))

# Introducir errores: precios negativos (devoluciones) en 2% de filas
neg_idx = np.random.choice(range(n_rows), size=int(0.02*n_rows), replace=False)
for idx in neg_idx:
    precios[idx] = -precios[idx]

# Crear DataFrame
df = pd.DataFrame({
    'fecha': fechas,
    'id_producto': prod_ids,
    'producto': prod_nombres,
    'categoria': prod_categorias,
    'id_tienda': tiendas_asignadas,
    'canal': canales_asignados,
    'unidades': unidades,
    'precio_unitario': precios,
    'tipo_promocion': promos
})

# Guardar como CSV
df.to_csv('data/raw_sales.csv', index=False, encoding='utf-8')
print("Archivo generado: data/raw_sales.csv")
print(f"Filas: {len(df)}")
print("Muestra de los primeros registros:")
print(df.head(10))
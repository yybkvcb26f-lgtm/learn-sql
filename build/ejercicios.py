"""Módulos, teoría y ejercicios de la app Aprende SQL."""

MODULOS = [
    {
        "id": "m1", "titulo": "1 · Repaso: SELECT y WHERE",
        "teoria": """SELECT columnas FROM tabla WHERE condición ORDER BY columna [ASC|DESC] LIMIT n;

• SELECT * trae todas las columnas.
• DISTINCT quita filas repetidas.
• ORDER BY ordena; DESC = de mayor a menor.
• LIMIT n se queda con las n primeras filas.

En SQL Server: LIMIT no existe, se usa SELECT TOP 5 ... """,
    },
    {
        "id": "m2", "titulo": "2 · Filtros avanzados",
        "teoria": """• AND / OR / NOT combinan condiciones (usa paréntesis si mezclas).
• IN ('a','b') → está en una lista.
• BETWEEN x AND y → rango, incluye los extremos.
• LIKE 'Ibu%' → empieza por «Ibu». % = cualquier texto, _ = un carácter.
• IS NULL / IS NOT NULL → nunca uses = NULL.""",
    },
    {
        "id": "m3", "titulo": "3 · Agregados y GROUP BY",
        "teoria": """COUNT(*), SUM(col), AVG(col), MIN(col), MAX(col)

SELECT categoria, COUNT(*) AS n
FROM productos
GROUP BY categoria
HAVING COUNT(*) > 2;

• Toda columna del SELECT que no esté agregada debe ir en el GROUP BY.
• WHERE filtra filas ANTES de agrupar; HAVING filtra grupos DESPUÉS.
• ROUND(x, 2) redondea a 2 decimales.""",
    },
    {
        "id": "m4", "titulo": "4 · JOIN: cruzar tablas",
        "teoria": """SELECT c.nombre, cu.saldo
FROM clientes c
JOIN cuentas cu ON cu.cliente_id = c.id;

• JOIN (INNER) → solo filas que casan en ambas tablas.
• LEFT JOIN → todas las de la izquierda, aunque no casen (lo demás sale NULL).
• Truco: LEFT JOIN + WHERE derecha.id IS NULL = «los que no tienen».
• Self join: una tabla consigo misma (p. ej. empleado y su jefe).""",
    },
    {
        "id": "m5", "titulo": "5 · Subconsultas y CASE",
        "teoria": """• Subconsulta: una consulta dentro de otra.
  WHERE precio > (SELECT AVG(precio) FROM productos)
  WHERE id IN (SELECT producto_id FROM pedidos)

• CASE crea categorías:
  CASE WHEN saldo < 0 THEN 'Negativo'
       WHEN saldo < 1000 THEN 'Bajo'
       ELSE 'Alto' END AS nivel""",
    },
    {
        "id": "m6", "titulo": "6 · Fechas y texto",
        "teoria": """Aquí las fechas son texto 'AAAA-MM-DD' (formato ISO), así que se pueden comparar y ordenar.

SQLite → SQL Server:
• strftime('%Y', fecha) → YEAR(fecha)
• strftime('%m', fecha) → MONTH(fecha)
• substr(txt, 1, 3) → SUBSTRING(txt, 1, 3)
• julianday(a) - julianday(b) → DATEDIFF(day, b, a)
• date('now') → GETDATE()
• || concatena → en SQL Server se usa +
• UPPER(), LOWER(), LENGTH() (LEN en SQL Server)""",
    },
    {
        "id": "m7", "titulo": "7 · CTE y funciones de ventana",
        "teoria": """CTE (WITH) = subconsulta con nombre, más legible:
WITH totales AS (SELECT ... GROUP BY ...)
SELECT * FROM totales WHERE ...;

Funciones de ventana (no agrupan filas):
• ROW_NUMBER() OVER (PARTITION BY x ORDER BY y)
• RANK() OVER (...)
• SUM(col) OVER (PARTITION BY x ORDER BY y) → acumulado
• LAG(col) OVER (ORDER BY y) → valor de la fila anterior

Funcionan igual en SQL Server.""",
    },
]

E = []


def ej(mod, sector, titulo, enunciado, solucion, pista):
    E.append({"id": f"e{len(E) + 1}", "modulo": mod, "sector": sector, "titulo": titulo,
              "enunciado": enunciado, "solucion": solucion.strip(), "pista": pista})


# --- Módulo 1
ej("m1", "farma", "Catálogo completo", "Muestra todas las columnas de la tabla productos.",
   "SELECT * FROM productos;", "SELECT * FROM ...")
ej("m1", "retail", "Ciudades con tienda", "Lista el nombre y la ciudad de todas las tiendas, ordenadas por ciudad (A-Z).",
   "SELECT nombre, ciudad FROM tiendas ORDER BY ciudad;", "ORDER BY ciudad")
ej("m1", "banca", "Segmentos distintos", "¿Qué segmentos de cliente existen? Una fila por segmento, sin repetir.",
   "SELECT DISTINCT segmento FROM clientes;", "DISTINCT")
ej("m1", "fmcg", "Las 5 referencias más caras", "Muestra nombre y precio_venta de las 5 referencias con mayor precio de venta.",
   "SELECT nombre, precio_venta FROM referencias ORDER BY precio_venta DESC LIMIT 5;", "ORDER BY ... DESC LIMIT 5")
ej("m1", "banca", "Cuentas en negativo", "Lista id, cliente_id y saldo de las cuentas con saldo negativo, de la más negativa a la menos.",
   "SELECT id, cliente_id, saldo FROM cuentas WHERE saldo < 0 ORDER BY saldo;", "WHERE saldo < 0 y ORDER BY saldo (ascendente)")

# --- Módulo 2
ej("m2", "farma", "Lotes bloqueados", "Lotes (todas las columnas) cuyo estado sea 'En cuarentena' o 'Rechazado'.",
   "SELECT * FROM lotes WHERE estado IN ('En cuarentena', 'Rechazado');", "IN ('...', '...')")
ej("m2", "farma", "Familia del ibuprofeno", "Nombre y precio de los productos cuyo nombre empieza por 'Ibuprofeno'.",
   "SELECT nombre, precio FROM productos WHERE nombre LIKE 'Ibuprofeno%';", "LIKE 'Ibuprofeno%'")
ej("m2", "retail", "Ventas medianas", "Todas las columnas de las ventas con importe entre 100 y 200 € (incluidos).",
   "SELECT * FROM ventas WHERE importe BETWEEN 100 AND 200;", "BETWEEN 100 AND 200")
ej("m2", "retail", "Sin jefe", "Nombre y puesto de los empleados que no tienen jefe (jefe_id vacío).",
   "SELECT nombre, puesto FROM empleados WHERE jefe_id IS NULL;", "IS NULL, nunca = NULL")
ej("m2", "banca", "Premium de Madrid o Barcelona", "Nombre y ciudad de los clientes Premium que viven en Madrid o en Barcelona.",
   "SELECT nombre, ciudad FROM clientes WHERE segmento = 'Premium' AND ciudad IN ('Madrid', 'Barcelona');",
   "Combina segmento = ... AND ciudad IN (...)")
ej("m2", "farma", "OTC baratos", "Nombre y precio de los productos sin receta (requiere_receta = 0) que cuestan menos de 3,5 €.",
   "SELECT nombre, precio FROM productos WHERE requiere_receta = 0 AND precio < 3.5;", "Los decimales se escriben con punto: 3.5")

# --- Módulo 3
ej("m3", "banca", "¿Cuántos clientes?", "Cuenta el número total de clientes. Una sola fila con el número.",
   "SELECT COUNT(*) FROM clientes;", "COUNT(*)")
ej("m3", "farma", "Productos por categoría", "Para cada categoría, cuántos productos hay. Columnas: categoria, número.",
   "SELECT categoria, COUNT(*) FROM productos GROUP BY categoria;", "GROUP BY categoria")
ej("m3", "retail", "Facturación por tienda", "Para cada tienda_id, el total vendido redondeado a 2 decimales, de mayor a menor.",
   "SELECT tienda_id, ROUND(SUM(importe), 2) AS total FROM ventas GROUP BY tienda_id ORDER BY total DESC;",
   "ROUND(SUM(importe), 2) ... GROUP BY tienda_id ORDER BY ... DESC")
ej("m3", "banca", "Saldo medio por tipo", "Saldo medio (redondeado a 2 decimales) por tipo de cuenta.",
   "SELECT tipo, ROUND(AVG(saldo), 2) FROM cuentas GROUP BY tipo;", "AVG + GROUP BY tipo")
ej("m3", "fmcg", "Distribuidores grandes", "distribuidor_id y total de cajas de los distribuidores que suman más de 11.000 cajas.",
   "SELECT distribuidor_id, SUM(cajas) FROM sell_in GROUP BY distribuidor_id HAVING SUM(cajas) > 11000;",
   "El filtro sobre un SUM va en HAVING, no en WHERE")
ej("m3", "farma", "Unidades en lotes liberados", "Total de unidades por producto_id, contando solo lotes 'Liberado'.",
   "SELECT producto_id, SUM(unidades) FROM lotes WHERE estado = 'Liberado' GROUP BY producto_id;",
   "WHERE antes del GROUP BY")

# --- Módulo 4
ej("m4", "banca", "Cliente y sus cuentas", "Nombre del cliente, tipo de cuenta y saldo para todas las cuentas.",
   "SELECT c.nombre, cu.tipo, cu.saldo FROM clientes c JOIN cuentas cu ON cu.cliente_id = c.id;",
   "JOIN cuentas cu ON cu.cliente_id = c.id")
ej("m4", "farma", "Pedidos con nombre", "Nombre de la farmacia, nombre del producto y unidades de cada pedido.",
   """SELECT f.nombre, p.nombre, pe.unidades
FROM pedidos pe
JOIN farmacias f ON f.id = pe.farmacia_id
JOIN productos p ON p.id = pe.producto_id;""", "Dos JOIN: uno a farmacias y otro a productos")
ej("m4", "banca", "Clientes sin cuenta", "Nombre de los clientes que no tienen ninguna cuenta.",
   "SELECT c.nombre FROM clientes c LEFT JOIN cuentas cu ON cu.cliente_id = c.id WHERE cu.id IS NULL;",
   "LEFT JOIN + WHERE cu.id IS NULL")
ej("m4", "farma", "Productos nunca pedidos", "Nombre de los productos que no aparecen en ningún pedido.",
   "SELECT p.nombre FROM productos p LEFT JOIN pedidos pe ON pe.producto_id = p.id WHERE pe.id IS NULL;",
   "Mismo truco: LEFT JOIN y IS NULL")
ej("m4", "retail", "Empleado y su jefe", "Nombre del empleado y nombre de su jefe (solo empleados que tienen jefe).",
   "SELECT e.nombre, j.nombre FROM empleados e JOIN empleados j ON j.id = e.jefe_id;",
   "Self join: empleados e JOIN empleados j ON j.id = e.jefe_id")
ej("m4", "fmcg", "Cajas por marca", "Nombre de la marca y total de cajas vendidas (sell-in), de mayor a menor.",
   """SELECT m.nombre, SUM(s.cajas) AS cajas
FROM sell_in s
JOIN referencias r ON r.id = s.referencia_id
JOIN marcas m ON m.id = r.marca_id
GROUP BY m.nombre
ORDER BY cajas DESC;""", "sell_in → referencias → marcas, luego GROUP BY marca")
ej("m4", "retail", "Ventas por ciudad", "Ciudad de la tienda y número de ventas, de más a menos.",
   """SELECT t.ciudad, COUNT(*) AS n
FROM ventas v JOIN tiendas t ON t.id = v.tienda_id
GROUP BY t.ciudad ORDER BY n DESC;""", "JOIN tiendas + COUNT(*) + GROUP BY")

# --- Módulo 5
ej("m5", "farma", "Por encima de la media", "Nombre y precio de los productos más caros que el precio medio.",
   "SELECT nombre, precio FROM productos WHERE precio > (SELECT AVG(precio) FROM productos);",
   "WHERE precio > (SELECT AVG(precio) FROM productos)")
ej("m5", "retail", "Mejor pagado", "Nombre y salario del empleado con el salario más alto.",
   "SELECT nombre, salario FROM empleados WHERE salario = (SELECT MAX(salario) FROM empleados);",
   "Subconsulta con MAX")
ej("m5", "farma", "Farmacias de antibióticos", "Nombre de las farmacias que han pedido algún producto de categoría 'Antibiótico'.",
   """SELECT nombre FROM farmacias WHERE id IN (
  SELECT pe.farmacia_id FROM pedidos pe JOIN productos p ON p.id = pe.producto_id
  WHERE p.categoria = 'Antibiótico');""", "WHERE id IN (subconsulta con los farmacia_id)")
ej("m5", "banca", "Nivel de saldo", "Para cada cuenta: id, saldo y una columna nivel = 'Negativo' (<0), 'Bajo' (<1000) o 'Alto'.",
   """SELECT id, saldo,
  CASE WHEN saldo < 0 THEN 'Negativo'
       WHEN saldo < 1000 THEN 'Bajo'
       ELSE 'Alto' END AS nivel
FROM cuentas;""", "CASE WHEN ... THEN ... ELSE ... END")
ej("m5", "fmcg", "Margen por referencia", "Nombre, margen unitario (precio_venta - precio_coste, 2 decimales) y 'Alto' si el margen > 1 €, si no 'Normal'.",
   """SELECT nombre, ROUND(precio_venta - precio_coste, 2) AS margen,
  CASE WHEN precio_venta - precio_coste > 1 THEN 'Alto' ELSE 'Normal' END
FROM referencias;""", "Puedes calcular con columnas: precio_venta - precio_coste")

# --- Módulo 6
ej("m6", "banca", "Altas por año", "Número de clientes dados de alta cada año. Columnas: año, número. Ordenado por año.",
   "SELECT strftime('%Y', fecha_alta) AS anio, COUNT(*) FROM clientes GROUP BY anio ORDER BY anio;",
   "strftime('%Y', fecha_alta)")
ej("m6", "retail", "Ventas por mes", "Total vendido por mes de 2026 ('2026-01', '2026-02'…), redondeado a 2 decimales, ordenado por mes.",
   "SELECT strftime('%Y-%m', fecha) AS mes, ROUND(SUM(importe), 2) FROM ventas GROUP BY mes ORDER BY mes;",
   "strftime('%Y-%m', fecha)")
ej("m6", "farma", "Caducan en 2027", "Todas las columnas de los lotes que caducan durante 2027.",
   "SELECT * FROM lotes WHERE fecha_caducidad BETWEEN '2027-01-01' AND '2027-12-31';",
   "Las fechas ISO se comparan como texto: BETWEEN '2027-01-01' AND '2027-12-31'")
ej("m6", "farma", "Vida útil", "id del lote y días entre fabricación y caducidad (columna dias, número entero).",
   "SELECT id, CAST(julianday(fecha_caducidad) - julianday(fecha_fabricacion) AS INTEGER) AS dias FROM lotes;",
   "julianday(a) - julianday(b), y CAST(... AS INTEGER)")
ej("m6", "fmcg", "Etiqueta", "Una columna con 'MARCA - categoria' en mayúsculas la marca, p. ej. 'FRESCOR - Bebidas'.",
   "SELECT UPPER(nombre) || ' - ' || categoria FROM marcas;", "UPPER() y || para concatenar")

# --- Módulo 7
ej("m7", "retail", "Ranking de vendedores", "Por cada tienda_id, el empleado_id que más ha vendido (importe total). Columnas: tienda_id, empleado_id, total (2 dec.).",
   """WITH t AS (
  SELECT tienda_id, empleado_id, ROUND(SUM(importe), 2) AS total,
         ROW_NUMBER() OVER (PARTITION BY tienda_id ORDER BY SUM(importe) DESC) AS rn
  FROM ventas GROUP BY tienda_id, empleado_id)
SELECT tienda_id, empleado_id, total FROM t WHERE rn = 1;""",
   "CTE + ROW_NUMBER() OVER (PARTITION BY tienda_id ORDER BY ... DESC) y quedarte con rn = 1")
ej("m7", "fmcg", "Acumulado mensual", "Cajas totales por mes y el acumulado del año. Columnas: mes, cajas, acumulado. Ordenado por mes.",
   """WITH m AS (SELECT mes, SUM(cajas) AS cajas FROM sell_in GROUP BY mes)
SELECT mes, cajas, SUM(cajas) OVER (ORDER BY mes) AS acumulado FROM m ORDER BY mes;""",
   "Primero agrupa por mes en un WITH; luego SUM(cajas) OVER (ORDER BY mes)")
ej("m7", "fmcg", "Variación vs mes anterior", "Por mes: cajas totales y diferencia con el mes anterior (NULL en el primero). Ordenado por mes.",
   """WITH m AS (SELECT mes, SUM(cajas) AS cajas FROM sell_in GROUP BY mes)
SELECT mes, cajas, cajas - LAG(cajas) OVER (ORDER BY mes) AS dif FROM m ORDER BY mes;""",
   "LAG(cajas) OVER (ORDER BY mes)")
ej("m7", "banca", "Top 3 clientes por saldo", "Nombre y saldo total (suma de sus cuentas, 2 dec.) de los 3 clientes con más saldo.",
   """WITH s AS (SELECT cliente_id, SUM(saldo) AS total FROM cuentas GROUP BY cliente_id)
SELECT c.nombre, ROUND(s.total, 2) AS total FROM s JOIN clientes c ON c.id = s.cliente_id
ORDER BY s.total DESC LIMIT 3;""", "WITH para sumar por cliente, luego JOIN con clientes")
ej("m7", "farma", "Peso de cada categoría", "Por categoría: unidades pedidas y % sobre el total (1 decimal). Ordenado de mayor a menor.",
   """WITH c AS (
  SELECT p.categoria, SUM(pe.unidades) AS uds
  FROM pedidos pe JOIN productos p ON p.id = pe.producto_id GROUP BY p.categoria)
SELECT categoria, uds, ROUND(100.0 * uds / SUM(uds) OVER (), 1) AS pct FROM c ORDER BY uds DESC;""",
   "SUM(uds) OVER () da el total general en cada fila. Multiplica por 100.0 para no perder decimales")

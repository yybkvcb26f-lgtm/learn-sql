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


def ej(mod, sector, titulo, enunciado, solucion, pista, orden=None):
    """orden: lista de (índice de columna, 'asc'|'desc') que el resultado debe respetar.
    Si se indica, se aceptan empates en cualquier orden."""
    e = {"id": f"e{len(E) + 1}", "modulo": mod, "sector": sector, "titulo": titulo,
         "enunciado": enunciado, "solucion": solucion.strip(), "pista": pista}
    if orden:
        e["orden"] = [list(o) for o in orden]
    E.append(e)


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


# ================= REPASO FINAL =================
MODULOS += [
    {"id": "r1", "titulo": "8 · Repaso final · Básico",
     "teoria": "Repaso de los niveles 1 a 3: SELECT, filtros, agregados y GROUP BY.\nEl enunciado te dice qué tabla usar."},
    {"id": "r2", "titulo": "9 · Repaso final · Intermedio",
     "teoria": "JOIN, LEFT JOIN, subconsultas, CASE y fechas.\nYa no se dice qué tablas usar: mira las tablas del sector y decide tú qué cruzar."},
    {"id": "r3", "titulo": "10 · Repaso final · Avanzado",
     "teoria": "CTE, funciones de ventana, agregados con condición y combinaciones de todo lo anterior.\nPiensa la consulta por pasos: primero el cálculo intermedio en un WITH, después el resultado final."},
]

D, A = "desc", "asc"

# ---- Básico
ej("r1", "farma", "Productos con receta", "En productos: nombre, categoria y precio de los productos que requieren receta, del más caro al más barato.",
   "SELECT nombre, categoria, precio FROM productos WHERE requiere_receta = 1 ORDER BY precio DESC;",
   "WHERE requiere_receta = 1 y ORDER BY precio DESC", [(2, D)])
ej("r1", "banca", "Clientes por ciudad", "En clientes: cuántos clientes hay en cada ciudad. Columnas: ciudad, número.",
   "SELECT ciudad, COUNT(*) FROM clientes GROUP BY ciudad;", "COUNT(*) con GROUP BY ciudad")
ej("r1", "retail", "Resumen del año", "En ventas: número de ventas, importe total y ticket medio (importe medio), los dos últimos redondeados a 2 decimales. Una sola fila.",
   "SELECT COUNT(*), ROUND(SUM(importe), 2), ROUND(AVG(importe), 2) FROM ventas;", "COUNT, SUM y AVG en la misma consulta, sin GROUP BY")
ej("r1", "fmcg", "Formatos en pack", "En referencias: nombre y precio_venta de las referencias cuyo nombre contiene la palabra 'Pack'.",
   "SELECT nombre, precio_venta FROM referencias WHERE nombre LIKE '%Pack%';", "LIKE '%Pack%': % delante y detrás")
ej("r1", "farma", "Lotes por estado", "En lotes: cuántos lotes hay en cada estado, de más a menos. Columnas: estado, número.",
   "SELECT estado, COUNT(*) AS n FROM lotes GROUP BY estado ORDER BY n DESC;", "GROUP BY estado y ORDER BY el recuento DESC", [(1, D)])
ej("r1", "banca", "Nóminas del primer trimestre", "En movimientos: todas las columnas de los movimientos con concepto 'Nómina' entre el 1 de enero y el 31 de marzo de 2026.",
   "SELECT * FROM movimientos WHERE concepto = 'Nómina' AND fecha BETWEEN '2026-01-01' AND '2026-03-31';",
   "Dos condiciones con AND; las fechas en formato 'AAAA-MM-DD'")
ej("r1", "retail", "Plantilla sin vendedores", "En empleados: nombre, puesto y salario de los empleados cuyo puesto no es 'Vendedor', de mayor a menor salario.",
   "SELECT nombre, puesto, salario FROM empleados WHERE puesto <> 'Vendedor' ORDER BY salario DESC;", "<> significa «distinto de»", [(2, D)])
ej("r1", "fmcg", "Canales clave", "En distribuidores: todas las columnas de los distribuidores del canal 'Gran distribución' u 'Online'.",
   "SELECT * FROM distribuidores WHERE canal IN ('Gran distribución', 'Online');", "IN con dos valores")
ej("r1", "banca", "Cuentas de ahorro", "En cuentas: saldo máximo, saldo mínimo y saldo medio (2 decimales) de las cuentas de tipo 'Ahorro'. Una sola fila.",
   "SELECT MAX(saldo), MIN(saldo), ROUND(AVG(saldo), 2) FROM cuentas WHERE tipo = 'Ahorro';", "MAX, MIN y AVG con un WHERE")
ej("r1", "farma", "Farmacias que más piden", "En pedidos: farmacia_id y total de unidades pedidas, solo de las farmacias que suman más de 400 unidades.",
   "SELECT farmacia_id, SUM(unidades) FROM pedidos GROUP BY farmacia_id HAVING SUM(unidades) > 400;", "El filtro sobre la suma va en HAVING")

# ---- Intermedio
ej("r2", "banca", "Clientes multicuenta", "Nombre del cliente y número de cuentas que tiene, solo los clientes con 2 cuentas o más. De más cuentas a menos.",
   """SELECT c.nombre, COUNT(*) AS n
FROM clientes c JOIN cuentas cu ON cu.cliente_id = c.id
GROUP BY c.id, c.nombre
HAVING COUNT(*) >= 2
ORDER BY n DESC;""", "JOIN de clientes con cuentas, GROUP BY por cliente (mejor por c.id) y HAVING", [(1, D)])
ej("r2", "farma", "Unidades por producto", "Nombre de cada producto y unidades totales pedidas, incluidos los que no se han pedido nunca (con 0). De más unidades a menos.",
   """SELECT p.nombre, COALESCE(SUM(pe.unidades), 0) AS uds
FROM productos p LEFT JOIN pedidos pe ON pe.producto_id = p.id
GROUP BY p.id, p.nombre
ORDER BY uds DESC;""", "LEFT JOIN para no perder productos; COALESCE(SUM(...), 0) convierte el NULL en 0", [(1, D)])
ej("r2", "retail", "Salario medio por ciudad", "Ciudad de la tienda y salario medio de sus empleados redondeado sin decimales, de mayor a menor.",
   """SELECT t.ciudad, ROUND(AVG(e.salario)) AS media
FROM empleados e JOIN tiendas t ON t.id = e.tienda_id
GROUP BY t.ciudad
ORDER BY media DESC;""", "ROUND(valor) sin segundo argumento redondea a 0 decimales", [(1, D)])
ej("r2", "fmcg", "Gran distribución por categoría", "Por categoría de marca: total de cajas vendidas en el canal 'Gran distribución'. Columnas: categoria, cajas.",
   """SELECT m.categoria, SUM(s.cajas)
FROM sell_in s
JOIN referencias r ON r.id = s.referencia_id
JOIN marcas m ON m.id = r.marca_id
JOIN distribuidores d ON d.id = s.distribuidor_id
WHERE d.canal = 'Gran distribución'
GROUP BY m.categoria;""", "Tres JOIN: sell_in → referencias → marcas, y sell_in → distribuidores")
ej("r2", "banca", "Clientes en números rojos", "Nombre y ciudad de los clientes que tienen al menos una cuenta con saldo negativo, sin repetir clientes.",
   """SELECT DISTINCT c.nombre, c.ciudad
FROM clientes c JOIN cuentas cu ON cu.cliente_id = c.id
WHERE cu.saldo < 0;""", "JOIN + WHERE saldo < 0 + DISTINCT (o una subconsulta con IN)")
ej("r2", "farma", "Pedidos de antibióticos", "Nombre de la farmacia y número de pedidos de productos de categoría 'Antibiótico' que ha hecho, de más a menos.",
   """SELECT f.nombre, COUNT(*) AS n
FROM pedidos pe
JOIN farmacias f ON f.id = pe.farmacia_id
JOIN productos p ON p.id = pe.producto_id
WHERE p.categoria = 'Antibiótico'
GROUP BY f.id, f.nombre
ORDER BY n DESC;""", "pedidos con farmacias y productos; filtra la categoría en el WHERE", [(1, D)])
ej("r2", "retail", "Por encima de la media", "Nombre, puesto y salario de los empleados que cobran más que la media de toda la plantilla, de mayor a menor salario.",
   """SELECT nombre, puesto, salario FROM empleados
WHERE salario > (SELECT AVG(salario) FROM empleados)
ORDER BY salario DESC;""", "Subconsulta con AVG en el WHERE", [(2, D)])
ej("r2", "banca", "Saldo por segmento", "Saldo total de las cuentas por segmento de cliente (2 decimales), de mayor a menor.",
   """SELECT c.segmento, ROUND(SUM(cu.saldo), 2) AS total
FROM cuentas cu JOIN clientes c ON c.id = cu.cliente_id
GROUP BY c.segmento
ORDER BY total DESC;""", "El segmento está en clientes y el saldo en cuentas", [(1, D)])
ej("r2", "farma", "Estado de caducidad", "Para cada lote: id, nombre del producto y 'Caducado' si su fecha de caducidad es anterior al '2026-12-01'; si no, 'Vigente'.",
   """SELECT l.id, p.nombre,
  CASE WHEN l.fecha_caducidad < '2026-12-01' THEN 'Caducado' ELSE 'Vigente' END
FROM lotes l JOIN productos p ON p.id = l.producto_id;""", "JOIN con productos y un CASE comparando fechas como texto")
ej("r2", "retail", "Madrid mes a mes", "Número de ventas por mes ('2026-01', '2026-02'…) de las tiendas de Madrid, ordenado por mes.",
   """SELECT strftime('%Y-%m', v.fecha) AS mes, COUNT(*)
FROM ventas v JOIN tiendas t ON t.id = v.tienda_id
WHERE t.ciudad = 'Madrid'
GROUP BY mes
ORDER BY mes;""", "strftime('%Y-%m', fecha) + JOIN con tiendas + WHERE ciudad", [(0, A)])

# ---- Avanzado
ej("r3", "retail", "Mejor que su tienda", "Empleados que cobran más que la media de su propia tienda. Columnas: nombre, tienda_id, salario y media de su tienda (2 decimales).",
   """WITH m AS (SELECT tienda_id, AVG(salario) AS media FROM empleados GROUP BY tienda_id)
SELECT e.nombre, e.tienda_id, e.salario, ROUND(m.media, 2)
FROM empleados e JOIN m ON m.tienda_id = e.tienda_id
WHERE e.salario > m.media;""", "Calcula la media por tienda en un WITH y cruza con empleados (o usa AVG(salario) OVER (PARTITION BY tienda_id))")
ej("r3", "banca", "Ingresos y gastos", "Para cada cliente con movimientos: nombre, total de ingresos (importes positivos) y total de gastos (importes negativos, expresados en positivo), ambos con 2 decimales.",
   """SELECT c.nombre,
  ROUND(SUM(CASE WHEN m.importe > 0 THEN m.importe ELSE 0 END), 2) AS ingresos,
  ROUND(SUM(CASE WHEN m.importe < 0 THEN -m.importe ELSE 0 END), 2) AS gastos
FROM movimientos m
JOIN cuentas cu ON cu.id = m.cuenta_id
JOIN clientes c ON c.id = cu.cliente_id
GROUP BY c.id, c.nombre;""", "SUM(CASE WHEN ... THEN importe ELSE 0 END): un agregado con condición por columna")
ej("r3", "fmcg", "Mejor mes de cada marca", "Para cada marca, el mes en que vendió más cajas. Columnas: marca, mes, cajas.",
   """WITH t AS (
  SELECT m.nombre AS marca, s.mes, SUM(s.cajas) AS cajas,
         RANK() OVER (PARTITION BY m.nombre ORDER BY SUM(s.cajas) DESC) AS rk
  FROM sell_in s
  JOIN referencias r ON r.id = s.referencia_id
  JOIN marcas m ON m.id = r.marca_id
  GROUP BY m.nombre, s.mes)
SELECT marca, mes, cajas FROM t WHERE rk = 1;""", "Agrupa por marca y mes, numera con RANK() OVER (PARTITION BY marca ...) y quédate con el 1")
ej("r3", "farma", "Podio por categoría", "Los 2 productos más pedidos (en unidades) de cada categoría. Columnas: categoria, producto, unidades, puesto (1 o 2).",
   """WITH t AS (
  SELECT p.categoria, p.nombre, SUM(pe.unidades) AS uds,
         ROW_NUMBER() OVER (PARTITION BY p.categoria ORDER BY SUM(pe.unidades) DESC) AS puesto
  FROM pedidos pe JOIN productos p ON p.id = pe.producto_id
  GROUP BY p.categoria, p.id, p.nombre)
SELECT categoria, nombre, uds, puesto FROM t WHERE puesto <= 2;""", "ROW_NUMBER() OVER (PARTITION BY categoria ORDER BY ... DESC) y WHERE puesto <= 2")
ej("r3", "retail", "Evolución mensual", "Importe vendido por mes (2 decimales) y variación en % respecto al mes anterior (1 decimal; NULL en el primero). Ordenado por mes.",
   """WITH m AS (SELECT strftime('%Y-%m', fecha) AS mes, SUM(importe) AS total FROM ventas GROUP BY mes)
SELECT mes, ROUND(total, 2),
  ROUND(100.0 * (total - LAG(total) OVER (ORDER BY mes)) / LAG(total) OVER (ORDER BY mes), 1) AS var_pct
FROM m ORDER BY mes;""", "LAG(total) OVER (ORDER BY mes) es el mes anterior; % = 100 × (actual − anterior) / anterior", [(0, A)])
ej("r3", "banca", "Saldo acumulado", "Movimientos de la cuenta 1: id, fecha, importe y saldo acumulado (2 decimales), ordenados por fecha y, a igual fecha, por id.",
   """SELECT id, fecha, importe,
  ROUND(SUM(importe) OVER (ORDER BY fecha, id), 2) AS acumulado
FROM movimientos WHERE cuenta_id = 1
ORDER BY fecha, id;""", "SUM(importe) OVER (ORDER BY fecha, id)", [(1, A), (0, A)])
ej("r3", "fmcg", "Margen por distribuidor", "Por distribuidor: nombre, margen bruto total (cajas × (precio_venta − precio_coste), 2 decimales) y % sobre el margen total (1 decimal). De mayor a menor margen.",
   """WITH t AS (
  SELECT d.nombre, SUM(s.cajas * (r.precio_venta - r.precio_coste)) AS margen
  FROM sell_in s
  JOIN referencias r ON r.id = s.referencia_id
  JOIN distribuidores d ON d.id = s.distribuidor_id
  GROUP BY d.id, d.nombre)
SELECT nombre, ROUND(margen, 2) AS margen, ROUND(100.0 * margen / SUM(margen) OVER (), 1) AS pct
FROM t ORDER BY margen DESC;""", "Margen por distribuidor en un WITH; luego SUM(margen) OVER () para el total", [(1, D)])
ej("r3", "farma", "Farmacias diversificadas", "Nombre de las farmacias que han pedido productos de al menos 5 categorías distintas y cuántas categorías son.",
   """SELECT f.nombre, COUNT(DISTINCT p.categoria) AS n
FROM pedidos pe
JOIN farmacias f ON f.id = pe.farmacia_id
JOIN productos p ON p.id = pe.producto_id
GROUP BY f.id, f.nombre
HAVING COUNT(DISTINCT p.categoria) >= 5;""", "COUNT(DISTINCT columna) cuenta valores distintos")
ej("r3", "retail", "Estrella de cada tienda", "Para cada tienda: ciudad, nombre del empleado con más ventas (en número) y cuántas ventas hizo. Si hay empate, salen todos.",
   """WITH t AS (
  SELECT ti.ciudad, e.nombre, COUNT(*) AS n,
         RANK() OVER (PARTITION BY v.tienda_id ORDER BY COUNT(*) DESC) AS rk
  FROM ventas v
  JOIN empleados e ON e.id = v.empleado_id
  JOIN tiendas ti ON ti.id = v.tienda_id
  GROUP BY v.tienda_id, ti.ciudad, e.id, e.nombre)
SELECT ciudad, nombre, n FROM t WHERE rk = 1;""", "RANK() en vez de ROW_NUMBER() para que los empates salgan todos")
ej("r3", "banca", "Clientes por encima de la media", "Nombre y saldo total (suma de sus cuentas, 2 decimales) de los clientes cuyo saldo total supera la media de saldo total por cliente. De mayor a menor.",
   """WITH s AS (SELECT cliente_id, SUM(saldo) AS total FROM cuentas GROUP BY cliente_id)
SELECT c.nombre, ROUND(s.total, 2) AS total
FROM s JOIN clientes c ON c.id = s.cliente_id
WHERE s.total > (SELECT AVG(total) FROM s)
ORDER BY s.total DESC;""", "Total por cliente en un WITH; compáralo con (SELECT AVG(total) FROM esa CTE)", [(1, D)])

"""Teoría ampliada de la app Aprende SQL (pestaña «Teoría»).

Formato del texto: párrafos separados por línea en blanco, `código` en línea,
**negrita** y líneas que empiezan por «• » como lista.
"""

TEORIA = [
    {
        "id": "m1", "titulo": "1 · Consultar datos: SELECT",
        "secciones": [
            {
                "titulo": "Cómo se lee una consulta",
                "sintaxis": "SELECT columnas\nFROM tabla\nWHERE condición\nGROUP BY columnas\nHAVING condición\nORDER BY columnas\nLIMIT n;",
                "texto": "Una consulta siempre se escribe en este orden, aunque casi todas las partes son opcionales. Solo `SELECT` es obligatorio, y en la práctica casi siempre va con `FROM`.\n\n"
                         "La base de datos **no la ejecuta en el orden en que se escribe**, sino así:\n"
                         "• `FROM`: de qué tabla salen los datos.\n"
                         "• `WHERE`: qué filas se quedan.\n"
                         "• `GROUP BY` y `HAVING`: cómo se agrupan y qué grupos se quedan.\n"
                         "• `SELECT`: qué columnas se muestran.\n"
                         "• `ORDER BY` y `LIMIT`: en qué orden y cuántas filas.\n\n"
                         "Este orden explica muchos errores; por ejemplo, por qué un alias creado en el `SELECT` no se puede usar en el `WHERE`.\n\n"
                         "El `;` marca el final de la consulta. Las mayúsculas en las órdenes no son obligatorias, pero ayudan a leer.",
                "ejemplo": "SELECT nombre, ciudad\nFROM clientes\nWHERE segmento = 'Premium'\nORDER BY nombre;",
                "errores": ["Escribir las partes en otro orden (por ejemplo, `WHERE` después de `ORDER BY`) da error de sintaxis."],
            },
            {
                "titulo": "SELECT y FROM",
                "sintaxis": "SELECT columna1, columna2 FROM tabla;\nSELECT * FROM tabla;",
                "texto": "`FROM` indica la tabla y `SELECT` las columnas que quieres ver, separadas por comas y en el orden en que quieres que salgan.\n\n"
                         "`*` significa «todas las columnas». Es cómodo para explorar una tabla, pero en consultas de verdad es mejor nombrar las columnas: el resultado es más claro y no cambia si alguien añade columnas a la tabla.\n\n"
                         "También puedes calcular columnas nuevas, como `precio * 1.21`.",
                "ejemplo": "SELECT nombre, precio, precio * 1.21 AS precio_con_iva\nFROM productos;",
                "errores": ["Poner una coma después de la última columna: `SELECT nombre, precio, FROM ...` da error.",
                            "Escribir mal el nombre de una columna: revisa la pestaña Tablas."],
            },
            {
                "titulo": "Alias con AS",
                "sintaxis": "SELECT columna AS nuevo_nombre FROM tabla;",
                "texto": "`AS` cambia el nombre con el que sale una columna en el resultado. Es muy útil con columnas calculadas, que si no salen con un nombre feo (la propia fórmula).\n\n"
                         "El alias solo existe en el resultado: la tabla no cambia. Si el alias lleva espacios o tildes, ponlo entre comillas dobles: `AS \"precio final\"`.",
                "ejemplo": "SELECT nombre AS producto, precio AS pvp\nFROM productos;",
                "errores": ["Usar el alias en el `WHERE`: no funciona, porque el `WHERE` se ejecuta antes que el `SELECT`."],
            },
            {
                "titulo": "DISTINCT",
                "sintaxis": "SELECT DISTINCT columna FROM tabla;",
                "texto": "Elimina las filas repetidas del resultado. Sirve para ver qué valores distintos tiene una columna.\n\n"
                         "Si pones varias columnas, `DISTINCT` quita las filas en las que **todas** coinciden, no cada columna por separado.",
                "ejemplo": "SELECT DISTINCT ciudad\nFROM clientes;",
                "errores": ["Pensar que `SELECT DISTINCT ciudad, segmento` da las ciudades sin repetir: da las combinaciones ciudad-segmento sin repetir."],
            },
            {
                "titulo": "ORDER BY",
                "sintaxis": "SELECT ... FROM tabla\nORDER BY columna1 [ASC|DESC], columna2 [ASC|DESC];",
                "texto": "Ordena el resultado. `ASC` es de menor a mayor (A-Z, fechas antiguas primero) y es la opción por defecto. `DESC` es de mayor a menor.\n\n"
                         "Con varias columnas, ordena por la primera y, cuando hay empate, por la segunda. Cada columna lleva su propio `ASC` o `DESC`.\n\n"
                         "Aquí sí puedes usar los alias del `SELECT`, porque `ORDER BY` se ejecuta después.\n\n"
                         "Sin `ORDER BY` el orden del resultado no está garantizado, aunque parezca que siempre sale igual.",
                "ejemplo": "SELECT nombre, ciudad, fecha_alta\nFROM clientes\nORDER BY ciudad ASC, fecha_alta DESC;",
                "errores": ["Poner `DESC` una sola vez al final pensando que afecta a todas las columnas: solo afecta a la última."],
            },
            {
                "titulo": "LIMIT",
                "sintaxis": "SELECT ... FROM tabla ORDER BY ... LIMIT n;",
                "texto": "Se queda solo con las primeras `n` filas. Casi siempre va con `ORDER BY`: «los 5 más caros» necesita primero ordenar por precio de mayor a menor.\n\n"
                         "**En SQL Server** no existe `LIMIT`; se escribe `SELECT TOP 5 nombre, precio FROM ...`.",
                "ejemplo": "SELECT nombre, precio_venta\nFROM referencias\nORDER BY precio_venta DESC\nLIMIT 5;",
                "errores": ["Usar `LIMIT` sin `ORDER BY`: te da 5 filas cualquiera."],
            },
        ],
    },
    {
        "id": "m2", "titulo": "2 · Filtrar filas: WHERE",
        "secciones": [
            {
                "titulo": "WHERE y comparaciones",
                "sintaxis": "SELECT ... FROM tabla\nWHERE columna operador valor;",
                "texto": "`WHERE` deja solo las filas que cumplen la condición. Operadores:\n"
                         "• `=` igual, `<>` o `!=` distinto.\n"
                         "• `<`, `<=`, `>`, `>=` para números, fechas y textos.\n\n"
                         "Los textos y las fechas van entre **comillas simples**: `'Madrid'`, `'2026-01-01'`. Los números van sin comillas y con punto decimal: `3.5`.\n\n"
                         "En estas tablas las fechas están guardadas como texto `AAAA-MM-DD`, así que se pueden comparar directamente.",
                "ejemplo": "SELECT id, cliente_id, saldo\nFROM cuentas\nWHERE saldo < 0;",
                "errores": ["Usar comillas dobles para textos: en SQL las comillas dobles son para nombres de columnas.",
                            "Escribir decimales con coma: `3,5` no es un número en SQL."],
            },
            {
                "titulo": "AND, OR y NOT",
                "sintaxis": "WHERE condición1 AND condición2\nWHERE condición1 OR condición2\nWHERE NOT condición",
                "texto": "• `AND`: se tienen que cumplir las dos.\n"
                         "• `OR`: basta con que se cumpla una.\n"
                         "• `NOT`: niega la condición.\n\n"
                         "`AND` se evalúa antes que `OR`, igual que la multiplicación antes que la suma. Si mezclas los dos, **usa paréntesis** para dejar claro lo que quieres.",
                "ejemplo": "SELECT nombre, ciudad, segmento\nFROM clientes\nWHERE segmento = 'Premium'\n  AND (ciudad = 'Madrid' OR ciudad = 'Barcelona');",
                "errores": ["Sin los paréntesis, la consulta de ejemplo devolvería los Premium de Madrid y además **todos** los clientes de Barcelona."],
            },
            {
                "titulo": "IN",
                "sintaxis": "WHERE columna IN (valor1, valor2, ...)\nWHERE columna NOT IN (...)",
                "texto": "Comprueba si el valor está en una lista. Es una forma corta de escribir varios `OR` sobre la misma columna.\n\n"
                         "En el nivel 5 verás que dentro de `IN` también puede ir otra consulta.",
                "ejemplo": "SELECT *\nFROM lotes\nWHERE estado IN ('En cuarentena', 'Rechazado');",
                "errores": ["Olvidar los paréntesis o las comillas de los textos."],
            },
            {
                "titulo": "BETWEEN",
                "sintaxis": "WHERE columna BETWEEN mínimo AND máximo",
                "texto": "Comprueba si el valor está en un rango. **Incluye los dos extremos**: equivale a `columna >= mínimo AND columna <= máximo`.\n\n"
                         "Funciona con números, fechas y textos. El mínimo siempre va primero.",
                "ejemplo": "SELECT *\nFROM ventas\nWHERE importe BETWEEN 100 AND 200;",
                "errores": ["Poner el valor mayor primero (`BETWEEN 200 AND 100`) no da error, pero devuelve 0 filas."],
            },
            {
                "titulo": "LIKE",
                "sintaxis": "WHERE columna LIKE 'patrón'",
                "texto": "Busca textos que encajen con un patrón. Comodines:\n"
                         "• `%` = cualquier texto, incluso vacío.\n"
                         "• `_` = exactamente un carácter.\n\n"
                         "Ejemplos: `'Ibu%'` empieza por «Ibu», `'%mg'` termina en «mg», `'%500%'` contiene «500».\n\n"
                         "En SQLite `LIKE` no distingue mayúsculas de minúsculas en letras sin tilde.",
                "ejemplo": "SELECT nombre, precio\nFROM productos\nWHERE nombre LIKE 'Ibuprofeno%';",
                "errores": ["Usar `=` con comodines: `nombre = 'Ibu%'` busca literalmente el texto «Ibu%»."],
            },
            {
                "titulo": "NULL: valores vacíos",
                "sintaxis": "WHERE columna IS NULL\nWHERE columna IS NOT NULL",
                "texto": "`NULL` significa «sin valor» o «desconocido». No es 0 ni un texto vacío.\n\n"
                         "Cualquier comparación con `NULL` da «desconocido», nunca verdadero, así que `columna = NULL` **no devuelve nunca ninguna fila**. Para buscar vacíos se usa siempre `IS NULL`.\n\n"
                         "En `empleados`, los encargados tienen `jefe_id` vacío porque no tienen jefe.",
                "ejemplo": "SELECT nombre, puesto\nFROM empleados\nWHERE jefe_id IS NULL;",
                "errores": ["Escribir `= NULL` o `<> NULL`: no da error, pero devuelve 0 filas."],
            },
        ],
    },
    {
        "id": "m3", "titulo": "3 · Resumir datos: agregados y GROUP BY",
        "secciones": [
            {
                "titulo": "Funciones de agregado",
                "sintaxis": "COUNT(*)  COUNT(columna)  SUM(columna)\nAVG(columna)  MIN(columna)  MAX(columna)",
                "texto": "Convierten muchas filas en un solo valor:\n"
                         "• `COUNT(*)` cuenta filas. `COUNT(columna)` cuenta solo las filas donde esa columna no es `NULL`.\n"
                         "• `SUM` suma, `AVG` hace la media, `MIN` y `MAX` dan el mínimo y el máximo.\n\n"
                         "Sin `GROUP BY`, el resultado es **una sola fila** con el resumen de toda la tabla (o de las filas que deje el `WHERE`).\n\n"
                         "`ROUND(valor, 2)` redondea a 2 decimales. Es muy habitual con `AVG` y `SUM`.",
                "ejemplo": "SELECT COUNT(*) AS cuentas,\n       ROUND(SUM(saldo), 2) AS saldo_total,\n       ROUND(AVG(saldo), 2) AS saldo_medio\nFROM cuentas;",
                "errores": ["Mezclar una columna normal con un agregado sin `GROUP BY`: `SELECT tipo, SUM(saldo) FROM cuentas` en SQLite no falla pero da un `tipo` cualquiera; en SQL Server da error."],
            },
            {
                "titulo": "GROUP BY",
                "sintaxis": "SELECT columna, AGREGADO(...)\nFROM tabla\nGROUP BY columna;",
                "texto": "Divide las filas en grupos (una por cada valor distinto de la columna) y calcula el agregado **dentro de cada grupo**. Es como una tabla dinámica de Excel.\n\n"
                         "Regla de oro: cada columna del `SELECT` tiene que estar en el `GROUP BY` o dentro de una función de agregado.\n\n"
                         "Puedes agrupar por varias columnas: `GROUP BY tienda_id, empleado_id` hace un grupo por cada combinación.",
                "ejemplo": "SELECT tipo,\n       COUNT(*) AS cuentas,\n       ROUND(AVG(saldo), 2) AS saldo_medio\nFROM cuentas\nGROUP BY tipo\nORDER BY saldo_medio DESC;",
                "errores": ["Poner en el `SELECT` una columna que no está en el `GROUP BY` ni agregada.",
                            "Olvidar el `GROUP BY` y obtener una sola fila."],
            },
            {
                "titulo": "WHERE frente a HAVING",
                "sintaxis": "SELECT ...\nFROM tabla\nWHERE condición_sobre_filas\nGROUP BY ...\nHAVING condición_sobre_grupos;",
                "texto": "• `WHERE` filtra **filas antes** de agrupar. No puede usar agregados.\n"
                         "• `HAVING` filtra **grupos después** de agrupar. Es donde van las condiciones con `SUM`, `COUNT`…\n\n"
                         "Se pueden usar los dos en la misma consulta. En el ejemplo: primero se quedan solo los lotes liberados, luego se agrupa por producto y al final se quedan los productos con más de 5.000 unidades.",
                "ejemplo": "SELECT producto_id, SUM(unidades) AS uds\nFROM lotes\nWHERE estado = 'Liberado'\nGROUP BY producto_id\nHAVING SUM(unidades) > 5000;",
                "errores": ["Poner `WHERE SUM(unidades) > 5000`: da error de uso de agregado."],
            },
        ],
    },
    {
        "id": "m4", "titulo": "4 · Cruzar tablas: JOIN",
        "secciones": [
            {
                "titulo": "Por qué hay varias tablas",
                "sintaxis": "tabla_hija.columna_id  →  tabla_madre.id",
                "texto": "Para no repetir datos, la información se reparte en tablas relacionadas. `cuentas` no guarda el nombre del cliente, sino su `cliente_id`, que apunta al `id` de `clientes`.\n\n"
                         "• La **clave primaria** (`id`) identifica cada fila de una tabla.\n"
                         "• La **clave foránea** (`cliente_id`, `producto_id`…) apunta a la clave primaria de otra tabla.\n\n"
                         "`JOIN` sirve para volver a juntar esa información en una sola consulta.",
                "ejemplo": "SELECT id, cliente_id, tipo, saldo\nFROM cuentas;",
                "errores": [],
            },
            {
                "titulo": "INNER JOIN",
                "sintaxis": "SELECT a.columna, b.columna\nFROM tabla_a a\nJOIN tabla_b b ON b.columna_id = a.id;",
                "texto": "Une cada fila de una tabla con las filas de la otra que cumplen la condición del `ON`. Solo salen las filas que **tienen pareja en las dos tablas**. `JOIN` e `INNER JOIN` son lo mismo.\n\n"
                         "Los **alias de tabla** (`clientes c`) acortan la consulta. Cuando una columna existe en las dos tablas (como `id` o `nombre`), hay que indicar de cuál es: `c.nombre`.\n\n"
                         "Puedes encadenar varios `JOIN` para unir tres o más tablas.",
                "ejemplo": "SELECT c.nombre, cu.tipo, cu.saldo\nFROM clientes c\nJOIN cuentas cu ON cu.cliente_id = c.id;",
                "errores": ["Olvidar el `ON`: cada fila se cruza con todas las de la otra tabla y salen miles de filas.",
                            "No poner el alias delante de una columna repetida: error de columna ambigua."],
            },
            {
                "titulo": "LEFT JOIN",
                "sintaxis": "SELECT ...\nFROM tabla_a a\nLEFT JOIN tabla_b b ON b.columna_id = a.id;",
                "texto": "Devuelve **todas** las filas de la tabla de la izquierda (la del `FROM`), tengan pareja o no. Si no tienen, las columnas de la tabla de la derecha salen como `NULL`.\n\n"
                         "Truco muy usado: `LEFT JOIN` + `WHERE b.id IS NULL` da «los que no tienen». Por ejemplo, clientes sin cuentas o productos que nadie ha pedido.",
                "ejemplo": "SELECT c.nombre, cu.id AS cuenta\nFROM clientes c\nLEFT JOIN cuentas cu ON cu.cliente_id = c.id\nWHERE cu.id IS NULL;",
                "errores": ["Filtrar en el `WHERE` por una columna de la tabla de la derecha (por ejemplo `cu.tipo = 'Ahorro'`): elimina las filas sin pareja y el `LEFT JOIN` se comporta como un `JOIN` normal."],
            },
            {
                "titulo": "Self join",
                "sintaxis": "SELECT e.nombre, j.nombre\nFROM empleados e\nJOIN empleados j ON j.id = e.jefe_id;",
                "texto": "Una tabla unida consigo misma. Se usa cuando una columna apunta a otra fila de la misma tabla, como `jefe_id` en `empleados`.\n\n"
                         "Hacen falta dos alias distintos para tratar la tabla como si fueran dos: `e` para el empleado y `j` para el jefe.",
                "ejemplo": "SELECT e.nombre AS empleado, j.nombre AS jefe\nFROM empleados e\nJOIN empleados j ON j.id = e.jefe_id;",
                "errores": [],
            },
            {
                "titulo": "JOIN con GROUP BY",
                "sintaxis": "SELECT b.columna, AGREGADO(a.columna)\nFROM a JOIN b ON ...\nGROUP BY b.columna;",
                "texto": "Es lo más habitual en informes: primero se unen las tablas para tener los nombres y después se agrupa. El `JOIN` se ejecuta antes que el `GROUP BY`.",
                "ejemplo": "SELECT t.ciudad, COUNT(*) AS ventas,\n       ROUND(SUM(v.importe), 2) AS total\nFROM ventas v\nJOIN tiendas t ON t.id = v.tienda_id\nGROUP BY t.ciudad\nORDER BY total DESC;",
                "errores": [],
            },
        ],
    },
    {
        "id": "m5", "titulo": "5 · Subconsultas y CASE",
        "secciones": [
            {
                "titulo": "Subconsulta que devuelve un valor",
                "sintaxis": "WHERE columna > (SELECT AGREGADO(...) FROM ...)",
                "texto": "Una subconsulta es una consulta entre paréntesis dentro de otra. La de dentro se calcula primero.\n\n"
                         "Si devuelve **un solo valor** (una fila y una columna), se puede comparar con `=`, `>`, `<`… Es la forma de responder a «los que están por encima de la media» o «el que tiene el máximo».",
                "ejemplo": "SELECT nombre, precio\nFROM productos\nWHERE precio > (SELECT AVG(precio) FROM productos);",
                "errores": ["Usar `=` con una subconsulta que devuelve varias filas: hay que usar `IN`.",
                            "Escribir `WHERE precio > AVG(precio)`: los agregados no van en el `WHERE`, por eso hace falta la subconsulta."],
            },
            {
                "titulo": "Subconsulta con IN",
                "sintaxis": "WHERE columna IN (SELECT columna FROM ...)",
                "texto": "Si la subconsulta devuelve una lista de valores (una columna, varias filas), se usa con `IN` o `NOT IN`.\n\n"
                         "Muchas veces se puede conseguir lo mismo con un `JOIN`. La subconsulta suele leerse más fácil cuando solo necesitas filtrar y no mostrar columnas de la otra tabla.",
                "ejemplo": "SELECT nombre\nFROM farmacias\nWHERE id IN (\n  SELECT pe.farmacia_id\n  FROM pedidos pe\n  JOIN productos p ON p.id = pe.producto_id\n  WHERE p.categoria = 'Antibiótico'\n);",
                "errores": ["Que la subconsulta devuelva varias columnas: con `IN` solo puede devolver una."],
            },
            {
                "titulo": "CASE",
                "sintaxis": "CASE\n  WHEN condición1 THEN resultado1\n  WHEN condición2 THEN resultado2\n  ELSE resultado_por_defecto\nEND AS nombre_columna",
                "texto": "Es el «si… entonces…» de SQL, como la función `SI` de Excel. Crea una columna nueva según condiciones.\n\n"
                         "Las condiciones se revisan **en orden** y se usa la primera que se cumpla. Si ninguna se cumple, se usa el `ELSE`; si no hay `ELSE`, sale `NULL`.\n\n"
                         "`CASE` se puede usar en el `SELECT`, en el `ORDER BY` y dentro de agregados, por ejemplo `SUM(CASE WHEN ... THEN 1 ELSE 0 END)` para contar con condición.",
                "ejemplo": "SELECT id, saldo,\n  CASE\n    WHEN saldo < 0 THEN 'Negativo'\n    WHEN saldo < 1000 THEN 'Bajo'\n    ELSE 'Alto'\n  END AS nivel\nFROM cuentas;",
                "errores": ["Olvidar el `END`.",
                            "Poner las condiciones en mal orden: si pones primero `saldo < 1000`, los saldos negativos también entran ahí."],
            },
        ],
    },
    {
        "id": "m6", "titulo": "6 · Fechas y textos",
        "secciones": [
            {
                "titulo": "Fechas en esta app",
                "sintaxis": "'AAAA-MM-DD'   por ejemplo '2026-03-15'",
                "texto": "SQLite no tiene un tipo de dato «fecha»: aquí las fechas se guardan como texto con formato ISO. Gracias a ese formato, ordenar y comparar textos equivale a ordenar y comparar fechas.\n\n"
                         "Para filtrar un año entero: `WHERE fecha BETWEEN '2026-01-01' AND '2026-12-31'`.\n\n"
                         "**En SQL Server** las fechas tienen su propio tipo (`DATE`, `DATETIME`) y las funciones cambian; abajo tienes la equivalencia.",
                "ejemplo": "SELECT *\nFROM lotes\nWHERE fecha_caducidad BETWEEN '2027-01-01' AND '2027-12-31'\nORDER BY fecha_caducidad;",
                "errores": ["Escribir la fecha como `15/03/2026`: no se compara bien con las fechas guardadas."],
            },
            {
                "titulo": "Extraer partes de una fecha",
                "sintaxis": "strftime('%Y', fecha)     -- año\nstrftime('%m', fecha)     -- mes\nstrftime('%Y-%m', fecha)  -- año-mes",
                "texto": "`strftime` saca la parte de la fecha que le pidas, según el formato: `%Y` año, `%m` mes, `%d` día. Se usa mucho para agrupar por año o por mes.\n\n"
                         "**En SQL Server:** `YEAR(fecha)`, `MONTH(fecha)`, `DAY(fecha)` y `FORMAT(fecha, 'yyyy-MM')`.",
                "ejemplo": "SELECT strftime('%Y-%m', fecha) AS mes,\n       ROUND(SUM(importe), 2) AS total\nFROM ventas\nGROUP BY mes\nORDER BY mes;",
                "errores": ["Escribir `%M` en mayúscula: en SQLite `%M` son los minutos, no el mes."],
            },
            {
                "titulo": "Diferencia entre fechas",
                "sintaxis": "julianday(fecha_fin) - julianday(fecha_inicio)",
                "texto": "`julianday` convierte una fecha en un número de días. Restando dos, obtienes los días que hay entre ellas. Con `CAST(... AS INTEGER)` lo dejas en un número entero.\n\n"
                         "`date('now')` da la fecha de hoy.\n\n"
                         "**En SQL Server:** `DATEDIFF(day, fecha_inicio, fecha_fin)` y `GETDATE()`.",
                "ejemplo": "SELECT id,\n  CAST(julianday(fecha_caducidad) - julianday(fecha_fabricacion) AS INTEGER) AS dias\nFROM lotes;",
                "errores": [],
            },
            {
                "titulo": "Funciones de texto",
                "sintaxis": "UPPER(txt)  LOWER(txt)  LENGTH(txt)\nSUBSTR(txt, inicio, longitud)\nREPLACE(txt, buscar, poner)\ntexto1 || texto2",
                "texto": "• `UPPER` y `LOWER` pasan a mayúsculas o minúsculas.\n"
                         "• `LENGTH` cuenta caracteres.\n"
                         "• `SUBSTR` recorta: `SUBSTR('Madrid', 1, 3)` da «Mad». La primera posición es 1.\n"
                         "• `REPLACE` cambia un texto por otro.\n"
                         "• `||` concatena (une) textos.\n\n"
                         "**En SQL Server:** `LEN` en vez de `LENGTH`, `SUBSTRING` en vez de `SUBSTR`, y `+` o `CONCAT()` para concatenar.",
                "ejemplo": "SELECT UPPER(nombre) || ' - ' || categoria AS etiqueta,\n       LENGTH(nombre) AS letras\nFROM marcas;",
                "errores": ["Usar `+` para unir textos en SQLite: intenta sumarlos como números."],
            },
        ],
    },
    {
        "id": "m7", "titulo": "7 · CTE y funciones de ventana",
        "secciones": [
            {
                "titulo": "CTE: WITH",
                "sintaxis": "WITH nombre AS (\n  SELECT ...\n)\nSELECT ... FROM nombre;",
                "texto": "Una CTE es una subconsulta con nombre que se define antes de la consulta principal. Luego se usa como si fuera una tabla más.\n\n"
                         "Sirve para dividir una consulta complicada en pasos y que se lea de arriba abajo. Puedes definir varias separadas por comas: `WITH a AS (...), b AS (...)`.\n\n"
                         "Solo existe mientras dura esa consulta. Funciona igual en SQL Server.",
                "ejemplo": "WITH saldo_cliente AS (\n  SELECT cliente_id, SUM(saldo) AS total\n  FROM cuentas\n  GROUP BY cliente_id\n)\nSELECT c.nombre, ROUND(s.total, 2) AS total\nFROM saldo_cliente s\nJOIN clientes c ON c.id = s.cliente_id\nORDER BY s.total DESC\nLIMIT 3;",
                "errores": ["Poner `;` después del paréntesis de la CTE: la CTE y la consulta principal son una sola instrucción."],
            },
            {
                "titulo": "Funciones de ventana: OVER",
                "sintaxis": "FUNCIÓN(...) OVER (\n  PARTITION BY columna\n  ORDER BY columna\n)",
                "texto": "Calculan algo sobre un grupo de filas, la «ventana», pero **sin juntar las filas** como hace `GROUP BY`: cada fila sigue apareciendo, con el cálculo al lado.\n\n"
                         "• `PARTITION BY` divide las filas en grupos (como `GROUP BY`, pero sin juntarlas). Si no lo pones, la ventana es toda la tabla.\n"
                         "• `ORDER BY` dentro del `OVER` indica el orden dentro de cada grupo.\n\n"
                         "Ejemplo típico: `SUM(uds) OVER ()` pone el total general en cada fila, y así se puede calcular el % de cada una.",
                "ejemplo": "WITH c AS (\n  SELECT p.categoria, SUM(pe.unidades) AS uds\n  FROM pedidos pe\n  JOIN productos p ON p.id = pe.producto_id\n  GROUP BY p.categoria\n)\nSELECT categoria, uds,\n  ROUND(100.0 * uds / SUM(uds) OVER (), 1) AS pct\nFROM c\nORDER BY uds DESC;",
                "errores": ["Dividir dos números enteros: `uds / total` da 0. Multiplica antes por `100.0` para trabajar con decimales."],
            },
            {
                "titulo": "ROW_NUMBER y RANK",
                "sintaxis": "ROW_NUMBER() OVER (PARTITION BY x ORDER BY y DESC)\nRANK()       OVER (PARTITION BY x ORDER BY y DESC)",
                "texto": "Numeran las filas dentro de cada grupo según un orden.\n"
                         "• `ROW_NUMBER` da 1, 2, 3… sin repetir, aunque haya empates.\n"
                         "• `RANK` da el mismo número a los empates y luego salta (1, 1, 3).\n\n"
                         "Para sacar «el mejor de cada grupo»: se numera en una CTE y luego se filtra `WHERE rn = 1`. No se puede filtrar directamente en el `WHERE` de la misma consulta, porque las funciones de ventana se calculan después.",
                "ejemplo": "WITH t AS (\n  SELECT tienda_id, empleado_id,\n         ROUND(SUM(importe), 2) AS total,\n         ROW_NUMBER() OVER (PARTITION BY tienda_id\n                            ORDER BY SUM(importe) DESC) AS rn\n  FROM ventas\n  GROUP BY tienda_id, empleado_id\n)\nSELECT tienda_id, empleado_id, total\nFROM t\nWHERE rn = 1;",
                "errores": ["Poner `WHERE ROW_NUMBER() OVER (...) = 1` en la misma consulta: da error."],
            },
            {
                "titulo": "Acumulados y LAG",
                "sintaxis": "SUM(col) OVER (ORDER BY fecha)   -- acumulado\nLAG(col) OVER (ORDER BY fecha)   -- valor de la fila anterior",
                "texto": "• `SUM(...) OVER (ORDER BY ...)` va sumando fila a fila: es el acumulado.\n"
                         "• `LAG(col)` trae el valor de la fila anterior; `LEAD(col)` el de la siguiente. Sirven para comparar con el periodo anterior. En la primera fila no hay anterior, así que sale `NULL`.\n\n"
                         "Funcionan igual en SQL Server.",
                "ejemplo": "WITH m AS (\n  SELECT mes, SUM(cajas) AS cajas\n  FROM sell_in\n  GROUP BY mes\n)\nSELECT mes, cajas,\n  SUM(cajas) OVER (ORDER BY mes) AS acumulado,\n  cajas - LAG(cajas) OVER (ORDER BY mes) AS dif_mes_anterior\nFROM m\nORDER BY mes;",
                "errores": [],
            },
        ],
    },
]

# Aprende SQL

App web para practicar SQL desde el móvil o el ordenador. No hace falta instalar nada.

- 39 ejercicios en 7 niveles: SELECT, filtros, GROUP BY, JOIN, subconsultas y CASE, fechas y texto, CTE y funciones de ventana.
- Datos de ejemplo de banca, farma, retail y FMCG.
- Corrección automática y pistas. El progreso se guarda en el navegador.
- Zona libre para hacer consultas sobre todas las tablas.
- Cada módulo incluye su equivalencia en SQL Server (T-SQL).

Funciona con [sql.js](https://github.com/sql-js/sql.js), que ejecuta SQLite en el navegador.

## Editar ejercicios
Los ejercicios están en `build/ejercicios.py` y los datos en `build/datos.py`. Después de cambiarlos, ejecuta `cd build && python3 construir.py` para regenerar `index.html`.

"""Genera los datos de ejemplo (deterministas) para la app Aprende SQL."""
import random
from datetime import date, timedelta

random.seed(42)


def q(v):
    if v is None:
        return "NULL"
    if isinstance(v, (int, float)):
        return str(v)
    return "'" + str(v).replace("'", "''") + "'"


def inserts(tabla, filas):
    return "\n".join(
        f"INSERT INTO {tabla} VALUES ({', '.join(q(v) for v in f)});" for f in filas
    )


def fecha(ini, fin):
    d0, d1 = date.fromisoformat(ini), date.fromisoformat(fin)
    return (d0 + timedelta(days=random.randint(0, (d1 - d0).days))).isoformat()


CIUDADES = ["Madrid", "Barcelona", "Valencia", "Sevilla", "Bilbao", "Zaragoza", "Málaga"]
NOMBRES = ["Lucía", "Hugo", "Martina", "Mateo", "Sofía", "Pablo", "Julia", "Daniel", "Paula",
           "Álvaro", "Carmen", "Javier", "Elena", "Diego", "Laura", "Sergio", "Marta", "Adrián",
           "Irene", "Carlos", "Nuria", "Raúl", "Ana", "Jorge"]
APELLIDOS = ["García", "López", "Martín", "Sánchez", "Gómez", "Ruiz", "Díaz", "Moreno",
             "Navarro", "Torres", "Romero", "Gil", "Ortega", "Castro", "Ramos", "Vega"]


def persona():
    return f"{random.choice(NOMBRES)} {random.choice(APELLIDOS)}"


def unicos(filas, i=1):
    """Evita nombres repetidos añadiendo un segundo apellido (sin tocar el azar)."""
    vistos, out, k = set(), [], 0
    for f in filas:
        f = list(f)
        while f[i] in vistos:
            f[i] = f"{f[i]} {APELLIDOS[-1 - k % len(APELLIDOS)]}"
            k += 1
        vistos.add(f[i]); out.append(tuple(f))
    return out


sql = []

# ---------------- BANCA ----------------
sql.append("""
CREATE TABLE clientes (id INTEGER PRIMARY KEY, nombre TEXT, ciudad TEXT, fecha_alta TEXT, segmento TEXT);
CREATE TABLE cuentas (id INTEGER PRIMARY KEY, cliente_id INTEGER REFERENCES clientes(id), tipo TEXT, saldo REAL, fecha_apertura TEXT);
CREATE TABLE movimientos (id INTEGER PRIMARY KEY, cuenta_id INTEGER REFERENCES cuentas(id), fecha TEXT, importe REAL, concepto TEXT);
""")
clientes = []
for i in range(1, 31):
    seg = random.choices(["Particular", "Premium", "Empresa"], [6, 2, 2])[0]
    clientes.append((i, persona(), random.choice(CIUDADES), fecha("2015-01-01", "2026-06-30"), seg))
clientes = unicos(clientes)
sql.append(inserts("clientes", clientes))
cuentas, cid = [], 1
for c in clientes:
    for _ in range(random.choice([0, 1, 1, 2, 2, 3])):  # algunos clientes sin cuenta
        tipo = random.choice(["Corriente", "Ahorro", "Nómina", "Inversión"])
        saldo = round(random.uniform(-800, 60000 if c[4] != "Particular" else 15000), 2)
        cuentas.append((cid, c[0], tipo, saldo, fecha(c[3], "2026-09-30") if c[3] < "2026-09-30" else c[3]))
        cid += 1
sql.append(inserts("cuentas", cuentas))
CONCEPTOS = [("Nómina", 1), ("Transferencia recibida", 1), ("Bizum", 0), ("Supermercado", -1),
             ("Gasolinera", -1), ("Recibo luz", -1), ("Restaurante", -1), ("Hipoteca", -1),
             ("Comisión mantenimiento", -1), ("Cajero", -1)]
movs, mid = [], 1
for cu in cuentas:
    for _ in range(random.randint(2, 9)):
        conc, signo = random.choice(CONCEPTOS)
        if signo == 0:
            signo = random.choice([1, -1])
        imp = round(random.uniform(5, 2500 if conc in ("Nómina", "Transferencia recibida", "Hipoteca") else 300), 2)
        movs.append((mid, cu[0], fecha("2026-01-01", "2026-10-31"), signo * imp, conc))
        mid += 1
sql.append(inserts("movimientos", movs))

# ---------------- FARMA ----------------
sql.append("""
CREATE TABLE productos (id INTEGER PRIMARY KEY, nombre TEXT, principio_activo TEXT, categoria TEXT, precio REAL, requiere_receta INTEGER);
CREATE TABLE lotes (id INTEGER PRIMARY KEY, producto_id INTEGER REFERENCES productos(id), fecha_fabricacion TEXT, fecha_caducidad TEXT, unidades INTEGER, estado TEXT);
CREATE TABLE farmacias (id INTEGER PRIMARY KEY, nombre TEXT, provincia TEXT);
CREATE TABLE pedidos (id INTEGER PRIMARY KEY, farmacia_id INTEGER REFERENCES farmacias(id), producto_id INTEGER REFERENCES productos(id), fecha TEXT, unidades INTEGER);
""")
PRODS = [("Paracetamol 1g", "Paracetamol", "Analgésico", 2.5, 0), ("Ibuprofeno 600mg", "Ibuprofeno", "Antiinflamatorio", 3.1, 1),
         ("Omeprazol 20mg", "Omeprazol", "Digestivo", 4.2, 1), ("Amoxicilina 500mg", "Amoxicilina", "Antibiótico", 5.8, 1),
         ("Loratadina 10mg", "Loratadina", "Antihistamínico", 3.9, 0), ("Atorvastatina 20mg", "Atorvastatina", "Cardiovascular", 7.4, 1),
         ("Enalapril 10mg", "Enalapril", "Cardiovascular", 2.9, 1), ("Metformina 850mg", "Metformina", "Antidiabético", 2.2, 1),
         ("Ibuprofeno 400mg", "Ibuprofeno", "Antiinflamatorio", 2.4, 0), ("Azitromicina 500mg", "Azitromicina", "Antibiótico", 9.6, 1),
         ("Cetirizina 10mg", "Cetirizina", "Antihistamínico", 3.3, 0), ("Pantoprazol 40mg", "Pantoprazol", "Digestivo", 5.1, 1),
         ("Simvastatina 20mg", "Simvastatina", "Cardiovascular", 3.0, 1), ("Dexketoprofeno 25mg", "Dexketoprofeno", "Analgésico", 4.6, 1)]
sql.append(inserts("productos", [(i + 1, *p) for i, p in enumerate(PRODS)]))
lotes = []
for i in range(1, 41):
    fab = fecha("2023-01-01", "2026-09-30")
    cad = (date.fromisoformat(fab) + timedelta(days=random.choice([365, 730, 1095]))).isoformat()
    estado = random.choices(["Liberado", "En cuarentena", "Rechazado"], [7, 2, 1])[0]
    lotes.append((i, random.randint(1, len(PRODS)), fab, cad, random.choice([500, 1000, 2000, 5000, 10000]), estado))
sql.append(inserts("lotes", lotes))
farmacias = [(i, f"Farmacia {a}", random.choice(CIUDADES)) for i, a in enumerate(APELLIDOS[:12], 1)]
sql.append(inserts("farmacias", farmacias))
peds = [(i, random.randint(1, 12), random.randint(1, len(PRODS) - 2), fecha("2026-01-01", "2026-10-31"),
         random.choice([10, 20, 24, 50, 100, 120])) for i in range(1, 81)]
sql.append(inserts("pedidos", peds))

# ---------------- RETAIL ----------------
sql.append("""
CREATE TABLE tiendas (id INTEGER PRIMARY KEY, nombre TEXT, ciudad TEXT, metros2 INTEGER, apertura TEXT);
CREATE TABLE empleados (id INTEGER PRIMARY KEY, nombre TEXT, tienda_id INTEGER REFERENCES tiendas(id), puesto TEXT, salario REAL, jefe_id INTEGER REFERENCES empleados(id));
CREATE TABLE ventas (id INTEGER PRIMARY KEY, tienda_id INTEGER REFERENCES tiendas(id), empleado_id INTEGER REFERENCES empleados(id), fecha TEXT, importe REAL, unidades INTEGER);
""")
tiendas = [(i, f"Tienda {c}", c, random.choice([250, 400, 600, 900, 1200]), fecha("2010-01-01", "2024-12-31"))
           for i, c in enumerate(CIUDADES, 1)]
sql.append(inserts("tiendas", tiendas))
emps, eid = [], 1
for t in tiendas:
    jefe = eid
    emps.append((eid, persona(), t[0], "Encargado", round(random.uniform(30000, 38000), -2), None))
    eid += 1
    for _ in range(random.randint(2, 4)):
        puesto = random.choice(["Vendedor", "Vendedor", "Cajero", "Reponedor"])
        emps.append((eid, persona(), t[0], puesto, round(random.uniform(18000, 24000), -2), jefe))
        eid += 1
emps = unicos(emps)
sql.append(inserts("empleados", emps))
ventas = []
for i in range(1, 151):
    e = random.choice([e for e in emps if e[3] in ("Vendedor", "Cajero", "Encargado")])
    ventas.append((i, e[2], e[0], fecha("2026-01-01", "2026-10-31"), round(random.uniform(8, 450), 2), random.randint(1, 8)))
sql.append(inserts("ventas", ventas))

# ---------------- FMCG ----------------
sql.append("""
CREATE TABLE marcas (id INTEGER PRIMARY KEY, nombre TEXT, categoria TEXT);
CREATE TABLE referencias (id INTEGER PRIMARY KEY, marca_id INTEGER REFERENCES marcas(id), nombre TEXT, formato TEXT, precio_coste REAL, precio_venta REAL);
CREATE TABLE distribuidores (id INTEGER PRIMARY KEY, nombre TEXT, canal TEXT);
CREATE TABLE sell_in (id INTEGER PRIMARY KEY, referencia_id INTEGER REFERENCES referencias(id), distribuidor_id INTEGER REFERENCES distribuidores(id), mes TEXT, cajas INTEGER);
""")
MARCAS = [("Frescor", "Bebidas"), ("Brisa", "Bebidas"), ("Crujis", "Snacks"), ("Dorada", "Snacks"),
          ("Limpia+", "Limpieza"), ("Suave", "Cuidado personal"), ("Lácteos Norte", "Lácteos")]
sql.append(inserts("marcas", [(i, *m) for i, m in enumerate(MARCAS, 1)]))
FORM = {"Bebidas": ["Lata 33cl", "Botella 1L", "Pack 6x33cl"], "Snacks": ["Bolsa 150g", "Bolsa 40g"],
        "Limpieza": ["Botella 750ml", "Garrafa 3L"], "Cuidado personal": ["Bote 400ml", "Tubo 75ml"],
        "Lácteos": ["Brik 1L", "Pack 4x125g"]}
refs, rid = [], 1
for mi, (mn, cat) in enumerate(MARCAS, 1):
    for f in FORM[cat]:
        coste = round(random.uniform(0.3, 3.5), 2)
        refs.append((rid, mi, f"{mn} {f}", f, coste, round(coste * random.uniform(1.25, 2.2), 2)))
        rid += 1
sql.append(inserts("referencias", refs))
dists = [(1, "Mercasur", "Gran distribución"), (2, "SuperAhorro", "Gran distribución"), (3, "Cash Levante", "Cash & Carry"),
         (4, "HostelPro", "Horeca"), (5, "Tiendas Barrio", "Tradicional"), (6, "eCompra", "Online")]
sql.append(inserts("distribuidores", dists))
si, sid = [], 1
for m in range(1, 11):
    mes = f"2026-{m:02d}"
    for r in refs:
        for d in random.sample(dists, random.randint(1, 3)):
            si.append((sid, r[0], d[0], mes, random.randint(5, 400)))
            sid += 1
sql.append(inserts("sell_in", si))

SEED = "\n".join(sql)

TABLAS = {
    "banca": ["clientes", "cuentas", "movimientos"],
    "farma": ["productos", "lotes", "farmacias", "pedidos"],
    "retail": ["tiendas", "empleados", "ventas"],
    "fmcg": ["marcas", "referencias", "distribuidores", "sell_in"],
}

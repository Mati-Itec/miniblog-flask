
# Miniblog Flask (MySQL) — Entrega EFI

Proyecto base de un **miniblog en Flask** con MySQL, migraciones y templates para:
- Usuarios (registro / login / logout)
- Posts (crear, listar, ver, editar, eliminar)
- Comentarios (crear, eliminar propio)
- Categorias (etiquetas) con relacion muchos-a-muchos
- `context_processor` que expone `all_categories` en las vistas

## Tecnologías
- Python 3.10+
- Flask, Flask SQLAlchemy, Flask Migrate, Flask Login
- MySQL (conector `PyMySQL`)
- Bootstrap 5 via CDN

## Estructura
```
miniblog_flask/
├─ app/
│  ├─ __init__.py
│  ├─ models.py
│  ├─ routes.py
│  ├─ auth.py
│  ├─ utils.py
│  ├─ templates/
│  │  ├─ base.html
│  │  ├─ index.html
│  │  ├─ post_detail.html
│  │  ├─ new_post.html
│  │  ├─ edit_post.html
│  │  ├─ register.html
│  │  ├─ login.html
│  │  └─ _post_card.html
│  └─ static/
│     └─ styles.css
├─ migrations/  (se genera automáticamente)
├─ .env.example
├─ config.py
├─ seed.py
├─ run.py
├─ requirements.txt
└─ LICENSE
```

## Requisitos previos
- Tener MySQL levantado y un usuario con permisos.
- Crear una base de datos (por ejemplo `miniblog`):
```sql
CREATE DATABASE miniblog CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
```

## Configuración
1) Clona o copia este proyecto y crea un entorno virtual:
```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

2) Crea un archivo **.env** (puedes partir de `.env.example`) con tu cadena de conexión:
```
FLASK_APP=run.py
FLASK_DEBUG=1
SECRET_KEY=change-this-in-production
SQLALCHEMY_DATABASE_URI=mysql+pymysql://usuario:password@localhost/miniblog
```

> Si usas otra base/usuario/host, ajusta la URI.

3) Inicializa migraciones y crea tablas:
```bash
flask db init
flask db migrate -m "initial tables"
flask db upgrade
```

4) Carga datos de ejemplo:
```bash
python seed.py
```

5) Ejecuta la app:
```bash
flask run
```
Navega a http://127.0.0.1:5000
---
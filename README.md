# Tienda en Línea API

API RESTful desarrollada con Django y Django REST Framework para gestionar productos, carritos de compras y órdenes de venta.

---

## Tecnologías utilizadas

- Python 3.x
- Django 6.x
- Django REST Framework
- SimpleJWT
- drf-spectacular (Swagger)
- SQLite (desarrollo)

---

## Instalación paso a paso

### 1. Clona el repositorio
```bash
git clone <url-del-repositorio>
cd tienda_en_linea
```

### 2. Crea y activa el entorno virtual
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Linux/Mac
python -m venv venv
source venv/bin/activate
```

### 3. Instala las dependencias
```bash
pip install -r requirements.txt
```

### 4. Configura las variables de entorno
Crea un archivo `.env` en la raíz del proyecto:
```
SECRET_KEY=tu_clave_secreta_aqui
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1
```

### 5. Ejecuta las migraciones
```bash
python manage.py migrate
```

### 6. Crea un superusuario
```bash
python manage.py createsuperuser
```

### 7. Inicia el servidor
```bash
python manage.py runserver
```

### 8. Accede a la documentación
```
http://127.0.0.1:8000/api/docs/
```

---

## Variables de entorno

| Variable | Descripción | Valor por defecto |
|----------|-------------|-------------------|
| `SECRET_KEY` | Clave secreta de Django | Requerida |
| `DEBUG` | Modo debug | `True` |
| `ALLOWED_HOSTS` | Hosts permitidos | `localhost` |

---

## Endpoints disponibles

### Autenticación

| Método | Endpoint | Descripción | Auth |
|--------|----------|-------------|------|
| POST | `/api/auth/register/` | Registrar usuario | No |
| POST | `/api/auth/login/` | Obtener token JWT | No |
| POST | `/api/auth/refresh/` | Refrescar token | No |
| GET | `/api/auth/profile/` | Ver perfil | Sí |

### Productos

| Método | Endpoint | Descripción | Rol |
|--------|----------|-------------|-----|
| GET | `/api/products/` | Listar productos | Usuario |
| GET | `/api/products/{id}/` | Detalle de producto | Usuario |
| POST | `/api/products/` | Crear producto | Admin |
| PUT | `/api/products/{id}/` | Actualizar producto | Admin |
| DELETE | `/api/products/{id}/` | Eliminar producto | Admin |

### Carrito

| Método | Endpoint | Descripción | Auth |
|--------|----------|-------------|------|
| GET | `/api/cart/me/` | Ver carrito actual | Sí |
| POST | `/api/cart/add/` | Agregar producto | Sí |
| PATCH | `/api/cart/update/{item_id}/` | Modificar cantidad | Sí |
| DELETE | `/api/cart/remove/{item_id}/` | Eliminar producto | Sí |

### Órdenes

| Método | Endpoint | Descripción | Auth |
|--------|----------|-------------|------|
| GET | `/api/orders/` | Listar órdenes | Sí |
| GET | `/api/orders/{id}/` | Detalle de orden | Sí |
| POST | `/api/orders/create-from-cart/` | Crear orden | Sí |

---

## Ejemplos de uso

### Registrar usuario
```bash
curl -X POST http://127.0.0.1:8000/api/auth/register/ \
  -H "Content-Type: application/json" \
  -d '{
    "username": "usuario1",
    "email": "usuario1@email.com",
    "password": "pass1234",
    "password2": "pass1234"
  }'
```

### Obtener token
```bash
curl -X POST http://127.0.0.1:8000/api/auth/login/ \
  -H "Content-Type: application/json" \
  -d '{
    "username": "usuario1",
    "password": "pass1234"
  }'
```

### Listar productos
```bash
curl -X GET http://127.0.0.1:8000/api/products/ \
  -H "Authorization: Bearer <tu_token>"
```

### Agregar producto al carrito
```bash
curl -X POST http://127.0.0.1:8000/api/cart/add/ \
  -H "Authorization: Bearer <tu_token>" \
  -H "Content-Type: application/json" \
  -d '{
    "product_id": 1,
    "quantity": 2
  }'
```

### Crear orden desde el carrito
```bash
curl -X POST http://127.0.0.1:8000/api/orders/create-from-cart/ \
  -H "Authorization: Bearer <tu_token>" \
  -H "Content-Type: application/json" \
  -d '{
    "shipping_address": "Calle 123, Ciudad",
    "payment_method": "tarjeta"
  }'
```

---

## Roles de usuario

| Rol | Permisos |
|-----|----------|
| `user` | Ver productos, gestionar su carrito y órdenes |
| `admin` | Todo lo anterior + crear, editar y eliminar productos |

---

## Pruebas unitarias

```bash
# Ejecutar todas las pruebas
python manage.py test

# Ver cobertura
coverage run manage.py test
coverage report
```

Cobertura actual: **94%**

---

## Documentación interactiva

Swagger UI disponible en: `http://127.0.0.1:8000/api/docs/`
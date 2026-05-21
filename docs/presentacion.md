# Presentación Técnica — Tienda en Línea API

---

## 1. Arquitectura del sistema

### Estructura general
El proyecto sigue una arquitectura **REST API por capas** dividida en 4 aplicaciones Django independientes:

```
tienda_en_linea/
├── users/      → Autenticación y gestión de usuarios
├── products/   → Catálogo de productos
├── cart/       → Carrito de compras por usuario
└── orders/     → Órdenes de venta
```

### Flujo de una petición
```
Cliente → JWT Middleware → View → Serializer → Model → Base de datos
```

### Capas de la aplicación

| Capa | Archivo | Responsabilidad |
|------|---------|-----------------|
| Modelo | `models.py` | Estructura de datos y lógica de negocio |
| Serializer | `serializers.py` | Validación y transformación de datos |
| Vista | `views.py` | Lógica de cada endpoint |
| URL | `urls.py` | Enrutamiento de peticiones |

---

## 2. Decisiones técnicas clave

### ¿Por qué Django REST Framework?
- Serialización automática de modelos
- Sistema de permisos flexible
- Integración nativa con el ORM de Django
- Amplia comunidad y documentación

### ¿Por qué JWT (SimpleJWT)?
- Autenticación sin estado (stateless)
- No requiere sesiones en el servidor
- Token de acceso de corta duración (1 hora)
- Token de refresco de larga duración (7 días)

### ¿Por qué drf-spectacular?
- Genera documentación Swagger automáticamente
- Se mantiene sincronizada con el código
- Permite probar los endpoints directamente

### Sistema de roles
Se implementó un campo `role` en el modelo `CustomUser` con dos valores posibles:

| Rol | Descripción |
|-----|-------------|
| `user` | Usuario normal — acceso a carrito y órdenes propias |
| `admin` | Administrador — CRUD completo de productos |

### Principios aplicados

**SOLID:**
- `S` — Cada app tiene una sola responsabilidad
- `O` — Las vistas extienden mixins sin modificarlos
- `D` — Se usa `settings.AUTH_USER_MODEL` en lugar de importar el modelo directamente

**DRY:**
- `get_or_create_cart()` reutilizado en todas las acciones del carrito
- Serializers compartidos entre vistas relacionadas

---

## 3. Seguridad implementada

| Medida | Implementación |
|--------|----------------|
| Autenticación | JWT con SimpleJWT |
| Autorización | Permisos por rol (`IsAdminUserRole`) |
| CORS | django-cors-headers |
| Inyección SQL | ORM de Django (consultas parametrizadas) |
| XSS | Django escapa HTML por defecto |
| CSRF | Protección nativa de Django activa |

---

## 4. Modelos y relaciones

```
CustomUser (1) ──── (1) Cart
CustomUser (1) ──── (N) Order
Cart       (1) ──── (N) CartItem
CartItem   (N) ──── (1) Product
Order      (1) ──── (N) OrderItem
OrderItem  (N) ──── (1) Product
```

---

## 5. Endpoints implementados

| Método | Endpoint | Auth | Rol |
|--------|----------|------|-----|
| POST | `/api/auth/register/` | No | — |
| POST | `/api/auth/login/` | No | — |
| GET | `/api/auth/profile/` | Sí | cualquiera |
| GET | `/api/products/` | Sí | cualquiera |
| POST | `/api/products/` | Sí | admin |
| PUT/DELETE | `/api/products/{id}/` | Sí | admin |
| GET/POST | `/api/cart/` | Sí | cualquiera |
| POST | `/api/orders/create-from-cart/` | Sí | cualquiera |
| GET | `/api/orders/` | Sí | cualquiera |

---

## 6. Pruebas unitarias

- **Cobertura:** 94%
- **Total líneas:** 526
- **Módulo de pruebas:** `unittest` nativo de Django
- **Casos cubiertos:**
  - Autenticación y registro de usuarios
  - Permisos por rol en productos
  - Operaciones del carrito
  - Creación y consulta de órdenes
  - Casos de error (404, 400, 401, 403)

---

## 7. Posibles mejoras futuras

| Mejora | Descripción |
|--------|-------------|
| Base de datos | Migrar de SQLite a PostgreSQL en producción |
| Caché | Implementar Redis para cachear listado de productos |
| Pagos | Integrar pasarela de pagos real (Stripe, PayPal) |
| Imágenes | Agregar campo de imagen a productos con almacenamiento en S3 |
| Notificaciones | Enviar email al crear una orden |
| Rate limiting | Limitar peticiones por IP para prevenir abuso |
| Docker | Containerizar el proyecto para facilitar despliegue |
| CI/CD | Automatizar pruebas y despliegue con GitHub Actions |
| Paginación | Agregar paginación al listado de productos y órdenes |
| Refresh token rotation | Rotar el refresh token en cada uso para mayor seguridad |
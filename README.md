# AgroMarban - Mercado Agropecuario Multi-Vendedor

Plataforma mercado agropecuaria multi-vendedor diseñada para conectar productores rurales con compradores en Bolivia.

## Arquitectura

```
agromarket/
├── backend/          # Django REST Framework API
│   ├── config/       # Configuración del proyecto
│   ├── apps/         # Aplicaciones modulares
│   │   ├── users/    # Gestión de usuarios
│   │   ├── products/ # Productos y categorías
│   │   ├── orders/   # Pedidos y carrito
│   │   ├── payments/ # Sistema de pagos QR
│   │   ├── reviews/  # Reseñas y calificaciones
│   │   ├── chat/     # Chat en tiempo real
│   │   ├── notifications/
│   │   ├── vendors/  # Perfiles de vendedor
│   │   ├── categories/
│   │   └── analytics/
│   ├── static/
│   └── media/
├── frontend/         # Vue.js 3 + Vite
│   └── src/
│       ├── components/
│       ├── views/
│       ├── stores/   # Pinia
│       ├── services/ # API services
│       └── router/
└── docs/
```

## Stack Tecnológico

### Backend
- **Django 4.2** - Framework web Python
- **Django REST Framework** - API REST
- **PostgreSQL** - Base de datos
- **JWT** - Autenticación con SimpleJWT
- **Channels** - WebSockets para chat
- **Celery + Redis** - Tareas asíncronas

### Frontend
- **Vue.js 3** - Framework JavaScript
- **Vite** - Build tool
- **Pinia** - State management
- **Vue Router** - Routing
- **TailwindCSS** - CSS framework
- **Axios** - HTTP client

## Tipos de Usuario

| Rol | Funcionalidades |
|-----|-----------------|
| **Administrador** | Aprobar vendedores/productos, gestionar usuarios, dashboard, reportes |
| **Vendedor** | Crear tienda, subir productos, gestionar pedidos, estadísticas |
| **Comprador** | Comprar, carrito, favoritos, pedidos, reseñas, chat |

## Instalación

### Requisitos Previos
- Python 3.10+
- Node.js 18+
- PostgreSQL 14+
- Redis (opcional, para chat en tiempo real)

### Backend

```bash
cd backend

# Crear entorno virtual
python -m venv venv
source venv/bin/activate  # Linux/Mac
# venv\Scripts\activate   # Windows

# Instalar dependencias
pip install -r requirements.txt

# Configurar base de datos
createdb agromarket_db

# Configurar variables de entorno
cp .env.example .env
# Editar .env con tus credenciales

# Ejecutar migraciones
python manage.py makemigrations
python manage.py migrate

# Crear superusuario
python manage.py createsuperuser

# Ejecutar servidor
python manage.py runserver
```

### Frontend

```bash
cd frontend

# Instalar dependencias
npm install

# Ejecutar servidor de desarrollo
npm run dev
```

## Variables de Entorno

### Backend (.env)
```env
SECRET_KEY=django-insecure-tu-clave-secreta
DEBUG=True
ALLOWED_HOSTS=*

DB_NAME=agromarket_db
DB_USER=postgres
DB_PASSWORD=postgres
DB_HOST=localhost
DB_PORT=5432
```

## API Endpoints

### Autenticación
| Método | Endpoint | Descripción |
|--------|----------|-------------|
| POST | `/api/v1/auth/register/` | Registro de usuario |
| POST | `/api/v1/auth/login/` | Inicio de sesión |
| POST | `/api/v1/auth/token/refresh/` | Refrescar token |
| GET | `/api/v1/auth/me/` | Usuario actual |

### Productos
| Método | Endpoint | Descripción |
|--------|----------|-------------|
| GET | `/api/v1/products/` | Listar productos |
| POST | `/api/v1/products/` | Crear producto |
| GET | `/api/v1/products/{slug}/` | Detalle de producto |
| PUT | `/api/v1/products/{slug}/` | Actualizar producto |
| DELETE | `/api/v1/products/{slug}/` | Eliminar producto |
| GET | `/api/v1/products/featured/` | Productos destacados |
| GET | `/api/v1/products/my_products/` | Mis productos |

### Categorías
| Método | Endpoint | Descripción |
|--------|----------|-------------|
| GET | `/api/v1/products/categories/` | Listar categorías |
| GET | `/api/v1/products/categories/{slug}/products/` | Productos por categoría |

### Carrito
| Método | Endpoint | Descripción |
|--------|----------|-------------|
| GET | `/api/v1/orders/cart/` | Ver carrito |
| POST | `/api/v1/orders/cart/add/` | Agregar al carrito |
| PUT | `/api/v1/orders/cart/update_item/` | Actualizar cantidad |
| DELETE | `/api/v1/orders/cart/remove/` | Remover item |

### Pedidos
| Método | Endpoint | Descripción |
|--------|----------|-------------|
| GET | `/api/v1/orders/` | Listar pedidos |
| POST | `/api/v1/orders/` | Crear pedido |
| POST | `/api/v1/orders/{id}/update_status/` | Actualizar estado |

### Pagos
| Método | Endpoint | Descripción |
|--------|----------|-------------|
| POST | `/api/v1/payments/create_payment/` | Crear pago (QR) |
| POST | `/api/v1/payments/{id}/upload_receipt/` | Subir comprobante |
| POST | `/api/v1/payments/{id}/verify/` | Verificar pago (admin) |

### Vendedores
| Método | Endpoint | Descripción |
|--------|----------|-------------|
| POST | `/api/v1/vendors/register/` | Registrar tienda |
| GET | `/api/v1/vendors/my_profile/` | Mi perfil vendedor |
| POST | `/api/v1/vendors/{id}/approve/` | Aprobar vendedor (admin) |

### Chat
| Método | Endpoint | Descripción |
|--------|----------|-------------|
| GET | `/api/v1/chat/` | Conversaciones |
| POST | `/api/v1/chat/{id}/send_message/` | Enviar mensaje |
| POST | `/api/v1/chat/{id}/mark_read/` | Marcar como leído |

### Analíticas
| Método | Endpoint | Descripción |
|--------|----------|-------------|
| GET | `/api/v1/analytics/dashboard/` | Dashboard admin |
| GET | `/api/v1/analytics/vendor_stats/` | Estadísticas vendedor |
| GET | `/api/v1/analytics/export_orders/` | Exportar pedidos CSV |

## Sistema de Pagos QR

El sistema genera códigos QR para pagos en Bolivia:
1. El comprador crea un pedido
2. Se genera un código QR con los datos del pago
3. El comprador escanea y paga con su app bancaria
4. Sube el comprobante de pago
5. El administrador verifica el pago
6. El pedido se confirma

## Roles y Permisos

- **Admin**: Acceso total al sistema
- **Vendedor**: Gestión de productos y pedidos propios
- **Comprador**: Compras, carrito, favoritos, reseñas

## Despliegue en Producción

1. Configurar `DEBUG=False` en `.env`
2. Configurar `ALLOWED_HOSTS` con tu dominio
3. Usar PostgreSQL en producción
4. Configurar Redis para Celery y Channels
5. Usar Gunicorn + Nginx
6. Configurar HTTPS
7. Usar S3 para archivos de media

## Licencia

MIT License

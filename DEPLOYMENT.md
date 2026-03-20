# Instrucciones para desplegar en Render
# ====================================================

## OPCIÓN 1: RENDER (RECOMENDADO - MÁS FÁCIL)

### Paso 1: Preparar el repositorio
1. Push a GitHub con todos los archivos creados:
   ```bash
   git add .
   git commit -m "Configurar CI/CD y despliegue"
   git push origin main
   ```

### Paso 2: Crear cuenta en Render
1. Ir a https://render.com
2. Registrarse con GitHub (conecta tu repositorio)

### Paso 3: Crear servicio web
1. Dashboard → New Web Service
2. Seleccionar tu repositorio
3. Configurar:
   - **Name:** gestion-datos
   - **Environment:** Python 3
   - **Build Command:** `pip install -r requirements.txt`
   - **Start Command:** `gunicorn --bind 0.0.0.0:$PORT main:app`
   - **Plan:** Free (o Starter)

### Paso 4: Configurar variables de entorno
En el dashboard de Render:
Settings → Environment
```
DATABASE_URL=postgresql://user:pass@host:5432/dbname
DEBUG=False
SECRET_KEY=tu-clave-secreta
LOG_LEVEL=INFO
```

### Paso 5: Deploy automático
- Render despliega automáticamente cada vez que haces push a main
- Ver logs en: Logs → Web Service

---

## OPCIÓN 2: SUPABASE (PARA BASE DE DATOS + BACKEND)

Supabase = Firebase abierto (PostgreSQL + Auth + Storage)

### Paso 1: Crear proyecto en Supabase
1. Ir a https://supabase.com
2. New Project
3. Nombre: gestion_datos
4. Guardar DATABASE_URL (credentials)

### Paso 2: Desplegar funciones serverless (Edge Functions)
Si tienes APIs simples, puedes usar Edge Functions:

```bash
npm install -g supabase
supabase functions new mi_funcion
```

### Paso 3: Conectar base de datos
Actualizar .env.example:
```
SUPABASE_URL=https://xxxxx.supabase.co
SUPABASE_KEY=eyJhbGc...
DATABASE_URL=postgresql://postgres:password@host:5432/postgres
```

---

## OPCIÓN 3: RAILWAY (ALTERNATIVA A RENDER)

Similar a Render pero con mejor soporte para PostgreSQL:

1. Ir a https://railway.app
2. New Project → Deploy from GitHub
3. Seleccionar repositorio
4. Configurar como en Render
5. Railway despliega automáticamente

---

## ARCHIVOS NECESARIOS PARA DESPLIEGUE

✓ Dockerfile (ya creado)
✓ requirements.txt (ya creado)
✓ .env.example (ya creado)
✓ runtime.txt (ya creado para Render)
✓ build.sh (ya creado)
✓ .github/workflows/ci-cd.yml (ya creado)

Si usas FastAPI:
- requirements.txt debe incluir: fastapi, uvicorn, gunicorn

Si usas Flask:
- requirements.txt debe incluir: flask, gunicorn

---

## RESUMEN RÁPIDO

| Plataforma | Pros | Contras | Ideal para |
|-----------|------|---------|-----------|
| **Render** | Fácil, free tier, CI/CD auto | Menos configurable | Principiantes |
| **Supabase** | Backend + BD completo | Más complicado | Startups |
| **Railway** | Mejor BD integrada | Menos popular | Proyectos medios |

**RECOMENDACIÓN:** Comienza con Render (más simple), luego migra si necesitas.

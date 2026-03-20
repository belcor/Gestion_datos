# Documentación del proyecto

## Índice
- [Instalación](#instalación)
- [Estructura](#estructura)
- [Desarrollo](#desarrollo)
- [Testing](#testing)
- [Despliegue](#despliegue)

## Instalación

### Requisitos previos
- Python 3.11+
- pip o conda

### Pasos

1. Clonar el repositorio:
```bash
git clone https://github.com/usuario/gestion_datos.git
cd gestion_datos
```

2. Crear entorno virtual:
```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate      # Windows
```

3. Instalar dependencias:
```bash
pip install -r requirements.txt
```

4. Configurar variables de entorno:
```bash
cp .env.example .env
# Editar .env con tus valores
```

## Estructura

```
gestion_datos/
├── src/                 # Código principal
│   ├── __init__.py
│   └── main.py
├── tests/               # Tests unitarios
│   ├── conftest.py
│   └── test_*.py
├── config/              # Configuración
│   ├── settings.py      # Variables de entorno
│   └── logger.py        # Logging
├── data/                # Datos (no en git)
├── docs/                # Documentación
├── .github/workflows/   # CI/CD
├── .env.example         # Plantilla de entorno
├── .gitignore           # Git ignore
├── pytest.ini           # Config de pytest
├── requirements.txt     # Dependencias
├── Dockerfile           # Container
└── README.md            # Este archivo
```

## Desarrollo

### Ejecutar la aplicación:
```bash
python src/main.py
```

### Ejecutar tests:
```bash
pytest
pytest -v              # Verbose
pytest --cov          # Con cobertura
```

### Linting:
```bash
flake8 src tests
black src tests        # Formatear código
isort src tests        # Ordenar imports
```

## Testing

Los tests deben estar en `tests/` con nombres `test_*.py`.

Ejemplo:
```bash
pytest tests/test_main.py -v
```

## Despliegue

Ver [DEPLOYMENT.md](../DEPLOYMENT.md) para instrucciones de despliegue en Render, Railway o Supabase.

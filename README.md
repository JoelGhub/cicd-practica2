# Pipeline CI/CD con GitHub Actions + Docker 🐳

## 📚 Descripción
Este proyecto contiene un **pipeline CI/CD completo** usando **GitHub Actions** y **Docker** para aprender los conceptos básicos de integración y despliegue continuo.

## 🔄 Jobs del Pipeline

El pipeline tiene **4 jobs** principales que se ejecutan secuencialmente:

### 1. **BUILD** 🔨
- Descarga el código del repositorio
- Configura Python 3.9
- Instala las dependencias
- Ejecuta los tests unitarios
- Verifica que la aplicación funciona

### 2. **DOCKER** 🐳
- Construye una imagen Docker de la aplicación
- Prueba que la imagen funciona correctamente
- Lista las imágenes creadas
- Solo se ejecuta si BUILD tiene éxito

### 3. **DEPLOY** 🚀
- Despliega la aplicación (simulado)
- Solo se ejecuta en la rama `main`
- Solo se ejecuta si DOCKER tiene éxito

### 4. **NOTIFICAR** 📊
- Muestra un resumen del pipeline
- Se ejecuta siempre, incluso si hay errores

## 📁 Archivos del Proyecto

- **`.github/workflows/ci-cd.yml`**: Configuración del pipeline (¡archivo principal!)
- **`app.py`**: Aplicación Python simple de ejemplo
- **`test_app.py`**: Tests unitarios para la aplicación
- **`Dockerfile`**: Define cómo construir la imagen Docker
- **`requirements.txt`**: Dependencias de Python
- **`.dockerignore`**: Archivos que Docker debe ignorar
- **`README.md`**: Este archivo de documentación

## 🎯 Conceptos Clave que se Aprenden

1. **GitHub Actions**: Sistema de CI/CD de GitHub
2. **Jobs**: Tareas que se ejecutan en el pipeline
3. **Steps**: Pasos individuales dentro de cada job
4. **Docker**: Contenerización de aplicaciones
5. **Imagen Docker**: Empaquetado de la aplicación
6. **Triggers**: Cuándo se ejecuta el pipeline (`on: push`)
7. **Dependencias**: `needs` para ejecutar jobs en orden
8. **Condicionales**: `if` para controlar la ejecución

## 🚀 Cómo Usar Este Pipeline

1. Haz commit de tus cambios:
   ```bash
   git add .
   git commit -m "Mi primer pipeline con Docker"
   ```

2. Sube los cambios a GitHub:
   ```bash
   g� Probar Docker Localmente

Antes de hacer push, puedes probar Docker en tu máquina:

```bash
# Construir la imagen
docker build -t mi-app-practica:latest .

# Ejecutar el contenedor
docker run --rm mi-app-practica:latest

# Ver las imágenes
docker images
```

## 💡 Ejercicios Propuestos

1. Añade un nuevo test en `test_app.py`
2. Crea un nuevo job llamado "security" para análisis de seguridad
3. Añade una nueva función en `app.py` y su test correspondiente
4. Modifica el Dockerfile para incluir una nueva dependencia
5. Haz que el pipeline publique la imagen en Docker Hub

## 📖 Recursos Adicionales

- [Documentación GitHub Actions](https://docs.github.com/en/actions)
- [Documentación Docker](https://docs.docker.com/)
- [Buenas prácticas Dockerfile](https://docs.docker.com/develop/develop-images/dockerfile_best-practicesación al final

## 📖 Recursos Adicionales

- [Documentación GitLab CI/CD](https://docs.gitlab.com/ee/ci/)
- [YAML Syntax](https://docs.gitlab.com/ee/ci/yaml/)

---
**¡Buena suerte con tu aprendizaje de CI/CD!** 🎓

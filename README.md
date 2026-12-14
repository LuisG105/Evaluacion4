## Seguridad

* **Herramienta de IA:** ChatGPT

* **Prompt utilizado:** "¿Qué recomendaciones de seguridad debo aplicar en una API REST con Django REST Framework, autenticación por Token y MariaDB?"

* **Recomendaciones obtenidas:**
  1. Guardar el `SECRET_KEY` y las credenciales de base de datos en variables de entorno usando `python-dotenv` en lugar de dejarlas en el código fuente.
  2. Aplicar limitación de intentos (Throttling) en el endpoint `/login` para prevenir ataques de fuerza bruta.
  3. Desactivar `DEBUG = True` y restringir `ALLOWED_HOSTS` y `CORS_ALLOWED_ORIGINS` al desplegar en producción.
  
* **Implementación realizada:** Se implementó la recomendación 1 en `evaluacion4/settings.py` (junto con `.env` y `.gitignore`). **Motivo:** Evita exponer el `SECRET_KEY` y las credenciales de MariaDB al subir el código al repositorio público/compartido de GitHub sin alterar los endpoints solicitados.

#username: Admin
#password: Luis1234

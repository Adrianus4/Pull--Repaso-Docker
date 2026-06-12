# Imagen base ligera de Python
FROM python:3.11-slim

# Crear carpeta de trabajo dentro del contenedor
WORKDIR /app

# Copiar primero requirements (mejora cache)
COPY requirements.txt .

# Instalar dependencias
RUN pip install --no-cache-dir -r requirements.txt

# Copiar el resto del proyecto (app.py)
COPY . .

# Exponer el puerto de Streamlit
EXPOSE 8501

# Variables necesarias para que Streamlit funcione en Docker
ENV STREAMLIT_SERVER_PORT=8501
ENV STREAMLIT_SERVER_ADDRESS=0.0.0.0

# Comando para ejecutar la app
CMD ["streamlit", "run", "app.py", "--server.port=8501", "--server.address=0.0.0.0"]
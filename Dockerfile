############################
# STAGE 1: builder
############################
FROM python:3.13-slim AS builder

WORKDIR /install

# Dependencias de build (si en el futuro compilas algo)
RUN apt-get update && apt-get install -y \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

# Instalar dependencias Python en carpeta aislada
COPY requirements.txt .
RUN pip install --no-cache-dir --prefix=/install -r requirements.txt


############################
# STAGE 2: runtime / prod
############################
FROM python:3.13-slim

ENV PYTHONUNBUFFERED=1

WORKDIR /app

# Paquetes necesarios en producción
RUN apt-get update && apt-get install -y \
    cron \
    openssh-server \
    nano \
    && rm -rf /var/lib/apt/lists/*

# SSH runtime (aunque no lo uses aún)
# RUN mkdir /var/run/sshd

# Copiar dependencias ya construidas
COPY --from=builder /install /usr/local

# Copiar TODO el proyecto
COPY . /app

# Registrar cron
RUN chmod 0644 /app/crontab/app-cron \
    && crontab /app/crontab/app-cron

# Log para cron
RUN mkdir -p /app/logs \
    && touch /app/logs/cron.log

# EXPOSE 22

# Mantener contenedor vivo + cron
CMD ["sh", "-c", "cron && tail -f /app/logs/cron.log"]

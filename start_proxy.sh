#!/bin/bash
# start_proxy.sh - Inicializa o levanta el proxy de seguridad

source .env

# Generar archivo de whitelist dinámicamente
echo "Generando archivo de whitelist desde ALLOWED_EMAILS..."
rm -f emails_whitelist.txt
IFS=',' read -ra EMAILS <<< "$ALLOWED_EMAILS"
for i in "${EMAILS[@]}"; do
    echo "$i" | tr -d ' ' >> emails_whitelist.txt
done

echo "Levantando OAuth2 Proxy..."
docker compose -f docker-compose-proxy.yml up -d

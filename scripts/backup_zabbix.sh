#!/usr/bin/env bash
# =============================================================================
# backup_zabbix.sh — Backup automatizado da BD PostgreSQL e configs do Zabbix
# Executar em nms-server: sudo bash backup_zabbix.sh [dir_destino] [dias_retencao]
# =============================================================================
set -euo pipefail

BACKUP_DIR="${1:-/var/backups/zabbix}"
RETENTION_DAYS="${2:-7}"
TIMESTAMP="$(date +%Y%m%d_%H%M%S)"
DB_NAME="zabbix"

mkdir -p "${BACKUP_DIR}"

echo "[1/3] A exportar base de dados PostgreSQL (${DB_NAME})..."
sudo -u postgres pg_dump "${DB_NAME}" | gzip > "${BACKUP_DIR}/zabbix_db_${TIMESTAMP}.sql.gz"

echo "[2/3] A arquivar ficheiros de configuração (/etc/zabbix e /etc/nginx)..."
tar -czf "${BACKUP_DIR}/zabbix_conf_${TIMESTAMP}.tar.gz" /etc/zabbix /etc/nginx/conf.d 2>/dev/null || \
  tar -czf "${BACKUP_DIR}/zabbix_conf_${TIMESTAMP}.tar.gz" /etc/zabbix

echo "[3/3] A remover backups com mais de ${RETENTION_DAYS} dias..."
find "${BACKUP_DIR}" -type f -name "zabbix_*" -mtime "+${RETENTION_DAYS}" -delete

echo "[OK] Backup concluído em ${BACKUP_DIR}:"
ls -lh "${BACKUP_DIR}" | tail -n 5

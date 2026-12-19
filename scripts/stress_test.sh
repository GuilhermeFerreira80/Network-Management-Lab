#!/usr/bin/env bash
# =============================================================================
# stress_test.sh — Simulação controlada de carga e falhas para testes Zabbix
# Uso:
#   bash stress_test.sh cpu [segundos]         # Gera carga de CPU (default: 60s)
#   bash stress_test.sh mem [segundos]         # Gera pressão de RAM (default: 60s)
#   bash stress_test.sh net <ip_destino> [seg] # Gera tráfego de rede via iperf3
#   bash stress_test.sh nginx-down             # Para o Nginx (testar alerta/auto-remediação)
#   bash stress_test.sh nginx-up               # Arranca o Nginx manualmente
# =============================================================================
set -euo pipefail

MODE="${1:-help}"
ARG2="${2:-60}"
ARG3="${3:-30}"

case "$MODE" in
  cpu)
    echo "[*] A gerar carga de CPU durante ${ARG2}s com stress-ng..."
    stress-ng --cpu "$(nproc)" --cpu-load 90 --timeout "${ARG2}s" --metrics-brief
    ;;
  mem)
    echo "[*] A gerar carga de memória RAM (75%) durante ${ARG2}s com stress-ng..."
    stress-ng --vm 1 --vm-bytes 75% --timeout "${ARG2}s" --metrics-brief
    ;;
  net)
    if [[ "$ARG2" == "60" ]]; then
      echo "Erro: indique o IP de destino (onde 'iperf3 -s' está a correr)."
      echo "Exemplo: bash stress_test.sh net 10.10.20.20 30"
      exit 1
    fi
    echo "[*] A gerar tráfego de rede para ${ARG2} durante ${ARG3}s com iperf3..."
    iperf3 -c "$ARG2" -t "$ARG3" -P 2
    ;;
  nginx-down)
    echo "[*] A parar o serviço nginx para testar trigger/alerta/auto-remediação no Zabbix..."
    sudo systemctl stop nginx
    systemctl is-active nginx || echo "[!] Nginx encontra-se INATIVO."
    ;;
  nginx-up)
    echo "[*] A iniciar o serviço nginx..."
    sudo systemctl start nginx
    systemctl is-active nginx
    ;;
  *)
    echo "Uso: $0 {cpu [seg] | mem [seg] | net <ip> [seg] | nginx-down | nginx-up}"
    exit 1
    ;;
esac

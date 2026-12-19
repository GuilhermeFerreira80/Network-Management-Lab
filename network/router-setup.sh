#!/usr/bin/env bash
# =============================================================================
# router-setup.sh — Configuração inicial de IP Forwarding, NAT e UFW no router-gw
# Executar na VM router-gw: sudo bash router-setup.sh
# =============================================================================
set -euo pipefail

WAN_IF="${1:-enp0s3}"

echo "[1/4] A ativar IPv4 forwarding..."
cat <<EOF > /etc/sysctl.d/99-router-forwarding.conf
net.ipv4.ip_forward=1
EOF
sysctl --system > /dev/null

echo "[2/4] A configurar política de encaminhamento no UFW..."
sed -i 's/^DEFAULT_FORWARD_POLICY=.*/DEFAULT_FORWARD_POLICY="ACCEPT"/' /etc/default/ufw

echo "[3/4] A configurar NAT (MASQUERADE) na interface WAN (${WAN_IF})..."
if ! grep -q "# NAT-LAB-GR" /etc/ufw/before.rules; then
  cp /etc/ufw/before.rules /etc/ufw/before.rules.bak
  cat <<EOF | cat - /etc/ufw/before.rules.bak > /etc/ufw/before.rules
# NAT-LAB-GR
*nat
:POSTROUTING ACCEPT [0:0]
-A POSTROUTING -s 10.10.10.0/24 -o ${WAN_IF} -j MASQUERADE
-A POSTROUTING -s 10.10.20.0/24 -o ${WAN_IF} -j MASQUERADE
COMMIT

EOF
fi

echo "[4/4] A aplicar regras de firewall base no UFW..."
ufw allow from 10.10.10.0/24 to any port 22 proto tcp comment "SSH gestao"
ufw allow from 10.10.10.10 to any port 161 proto udp comment "SNMP Zabbix"
ufw allow from 10.10.10.10 to any port 10050 proto tcp comment "Zabbix Agent"
ufw --force enable
ufw reload

echo "Concluído! Estado do UFW e forwarding:"
sysctl net.ipv4.ip_forward
ufw status verbose

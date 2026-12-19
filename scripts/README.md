# Scripts Auxiliares (Sprint 3)

Scripts desenvolvidos para testes de monitorização, demonstração de alertas, backups e integração com a API do Zabbix.

## 1. `stress_test.sh` (Bash)
Executar em `srv-web` ou `srv-db` para simular carga e falhas reais durante os testes e a apresentação:

```bash
bash scripts/stress_test.sh cpu 60            # Carga de 90% CPU durante 60s
bash scripts/stress_test.sh mem 60            # Pressão de 75% RAM durante 60s
bash scripts/stress_test.sh net 10.10.20.20 30 # Tráfego iperf3 entre VMs (correr 'iperf3 -s' no destino)
bash scripts/stress_test.sh nginx-down        # Para o Nginx para disparar alerta e auto-remediação
```

## 2. `zabbix_api_report.py` (Python 3)
Consulta a API JSON-RPC do Zabbix 7.0 LTS (sem dependências externas) e exporta estado de hosts e problemas ativos:

```bash
python3 scripts/zabbix_api_report.py \
  --url http://192.168.56.10/api_jsonrpc.php \
  --user Admin --password zabbix \
  --json zabbix_report.json --csv zabbix_problems.csv
```

## 3. `backup_zabbix.sh` (Bash)
Executar em `nms-server` (ou agendar via `cron`) para fazer backup comprimido da base de dados PostgreSQL e de `/etc/zabbix`:

```bash
sudo bash scripts/backup_zabbix.sh /var/backups/zabbix 7
```

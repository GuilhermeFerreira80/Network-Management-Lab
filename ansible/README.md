# Automatização com Ansible (Sprint 3)

Este diretório contém o inventário, variáveis, templates Jinja2 e playbooks idempotentes para provisionar todo o laboratório **Network-Management-Lab**.

## Pré-requisitos em `nms-server`

```bash
sudo apt update && sudo apt install -y ansible git
git clone https://github.com/GuilhermeFerreira80/Network-Management-Lab.git
cd Network-Management-Lab/ansible
```

## 1. Testar Conectividade SSH com Todos os Hosts

```bash
ansible all -m ping
```

## 2. Executar o Provisionamento Completo

```bash
ansible-playbook playbooks/site.yml
```

Ou executar apenas um módulo específico:

```bash
ansible-playbook playbooks/01_base_network.yml
ansible-playbook playbooks/02_zabbix_server.yml
ansible-playbook playbooks/03_services.yml
ansible-playbook playbooks/04_monitoring.yml
```

## 3. Validar Idempotência e SNMPv3

1. Correr `ansible-playbook playbooks/site.yml` uma segunda vez e verificar `changed=0` em todos os hosts.
2. Testar consulta SNMPv3 a partir de `nms-server` para o `router-gw`:

```bash
snmpwalk -v3 -l authPriv -u zabbix_snmp \
  -a SHA -A 'SnmpAuthLab2026!' \
  -x AES -X 'SnmpPrivLab2026!' \
  10.10.10.1 1.3.6.1.2.1.1
```

3. Aceder ao Zabbix Web UI no browser do computador host: `http://192.168.56.10` (utilizador por omissão: `Admin` / password: `zabbix`).

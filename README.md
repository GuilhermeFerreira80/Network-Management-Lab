# Network-Management-Lab

Repositório do Trabalho Prático da unidade curricular de **Gestão de Redes (2026/2027)** — Departamento de Engenharia Informática e Sistemas (DEIS), Instituto Superior de Engenharia de Coimbra (ISEC — IPC).

## Grupo
- **Guilherme Ferreira** — branch [`guilherme`](../../tree/guilherme)
- **Gonçalo** — branch [`goncalo`](../../tree/goncalo)

## Stack do Laboratório
- **Plataforma / Hypervisor:** GNS3 Server v2.2.61 (`TP-GR-Network-Management-Lab`) — Cisco IOU L3/L2 + VMs Ubuntu QEMU
- **NMS:** Zabbix 7.0 LTS (PostgreSQL 16 + Nginx + PHP-FPM)
- **Automatização:** Ansible (playbooks idempotentes)
- **Topologia:** `R1-Core`, `SW1-Mgmt`, `SW2-Serv`, `nms-server`, `srv-web`, `srv-db` em 2 sub-redes (`10.10.10.0/24` e `10.10.20.0/24`)
- **Monitorização:** Zabbix Agent 2, SNMPv3 (`authPriv` SHA/AES) nos dispositivos Cisco + Linux, e Agentless (ICMP/HTTP)

## Estrutura do Repositório
- [TP.pdf](TP.pdf) — Enunciado oficial do trabalho prático
- [GUIAO.md](GUIAO.md) — Guião completo em 4 Sprints, topologia, relatório LaTeX e demonstração
- [LOGS.md](LOGS.md) — Diário de bordo, decisões técnicas e registo de problemas/soluções
- [network/](network/README.md) — Configurações Netplan das 4 VMs e script `router-setup.sh`
- [ansible/](ansible/README.md) — Inventário, variáveis, templates Jinja2 e playbooks Ansible
- [scripts/](scripts/README.md) — Scripts auxiliares (`stress_test.sh`, `zabbix_api_report.py`, `backup_zabbix.sh`)
- [relatorio/](relatorio/README.md) — Relatório final em LaTeX (`main.tex` + `referencias.bib`, escrita impessoal) pronto para Overleaf

## Fluxo de Trabalho com Git

```bash
# Clonar o repositório
git clone https://github.com/GuilhermeFerreira80/Network-Management-Lab.git
cd Network-Management-Lab

# Mudar para a respetiva branch
git checkout guilherme   # ou: git checkout goncalo

# Sincronizar com main antes de começar
git pull origin main

# Guardar alterações
git add .
git commit -m "descricao clara da alteracao"
git push origin <branch>
```

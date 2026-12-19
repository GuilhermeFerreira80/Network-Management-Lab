# Logs do Trabalho Prático — Gestão de Redes (2026/2027)

Este ficheiro serve como **diário de bordo** do grupo (**Guilherme Ferreira** e **Gonçalo**) para registar o progresso, decisões técnicas e problemas/soluções.  
A secção de **Problemas Encontrados e Soluções** servirá diretamente de base para o ponto **8.d** do relatório final em LaTeX.

---

## 1. Estado Geral por Sprint / Fase

| Fase / Sprint | Estado | Responsável(eis) | Notas |
|---|---|---|---|
| Setup do Repositório & Branches | Concluído | Guilherme | Repo ligado ao GitHub com branches `main`, `guilherme` e `goncalo` |
| Planeamento e Arquitetura | Concluído | Guilherme & Gonçalo | Stack definida: Zabbix 7.0 LTS + Ansible + VirtualBox + 4 VMs Ubuntu 24.04 |
| Sprint 1 — Infraestrutura e Rede (4 VMs) | Em curso | Guilherme & Gonçalo | Ficheiros Netplan e `router-setup.sh` criados; falta aplicar nas VMs VirtualBox |
| Sprint 2 — Zabbix 7.0 LTS & Monitorização | Pendente | Guilherme & Gonçalo | Server, Agent 2, SNMPv3, dashboards, alertas e auto-remediação |
| Sprint 3 — Automatização Ansible & Scripts | Em curso | Guilherme & Gonçalo | Playbooks Ansible e scripts criados; falta validar no laboratório |
| Sprint 4 — Relatório LaTeX & Demonstração | Pendente | Guilherme & Gonçalo | Escrita impessoal no Overleaf + ensaio da demo |

---

## 2. Decisões Técnicas

- **Ferramenta de Gestão de Redes (NMS):** Zabbix 7.0 LTS (com PostgreSQL 16 + Nginx + PHP-FPM)
- **Modos de Monitorização:** Zabbix Agent 2 (ativo/passivo), SNMPv3 (`authPriv`), Agentless (ICMP, HTTP Web Scenarios)
- **Ferramenta de Automatização:** Ansible (nó de controlo instalado em `nms-server`)
- **Hypervisor / Plataforma de Laboratório:** **GNS3 Server v2.2.61** (`http://100.76.165.109:3080/`, projeto `TP-GR-Network-Management-Lab`) com QEMU/KVM + Cisco IOU
- **Dispositivos de Rede:** `R1-Core` (Cisco IOU L3 15.4.1T), `SW1-Mgmt` e `SW2-Serv` (Cisco IOU L2 Iron), todos com **SNMPv3 (`authPriv` SHA/AES)**
- **Sistema Operativo das VMs Linux:** Ubuntu QEMU (`Ubuntu_Cloud`) para `nms-server`, `srv-web` e `srv-db`
- **Topologia de Rede (2 sub-redes + router Cisco + 2 switches Cisco):**
  - WAN: `NAT-Internet` ligado a `R1-Core` `e0/0` (DHCP + NAT overload)
  - Gestão (`10.10.10.0/24`): `R1-Core` `.1`, `SW1-Mgmt` `.2`, `nms-server` `.10`
  - Serviços (`10.10.20.0/24`): `R1-Core` `.1`, `SW2-Serv` `.2`, `srv-web` `.10`, `srv-db` `.20`
- **Notificações / Alertas:** Webhook Discord ou Telegram
- **Scripts Auxiliares:** `stress_test.sh` (Bash), `zabbix_api_report.py` (Python 3), `backup_zabbix.sh` (Bash)

---

## 3. Registo de Sessões de Trabalho

### [2026-12-19] — Montagem da Topologia no GNS3 Server e Configuração Cisco IOU
- **Autor:** Guilherme
- **Branch:** `guilherme` / `main`
- **Objetivo:** Migrar o laboratório para o GNS3 Server (`http://100.76.165.109:3080/`), criar o projeto `TP-GR-Network-Management-Lab` com equipamentos Cisco reais e configurar routing, NAT e SNMPv3.
- **O que foi feito:**
  - Criado o projeto `TP-GR-Network-Management-Lab` no GNS3 Server v2.2.61 via API REST.
  - Adicionados e interligados os nós: `NAT-Internet`, `R1-Core` (Cisco IOU L3), `SW1-Mgmt` e `SW2-Serv` (Cisco IOU L2), `nms-server` (2 GB RAM / 2 vCPU), `srv-web` (1 GB RAM) e `srv-db` (1 GB RAM), com caixas visuais de sub-redes.
  - Configurados `R1-Core`, `SW1-Mgmt` e `SW2-Serv` (IPs, NAT overload, SVI de gestão e **SNMPv3 `authPriv` SHA/AES**) e guardadas as configurações em `network/cisco/`.
  - Atualizado `ansible/inventory.ini`, `network/README.md` e `README.md` para refletir o GNS3 Server.
- **Próximos passos:**
  - Arrancar `nms-server`, `srv-web` e `srv-db` no GNS3, aplicar IPs estáticos + chaves SSH, duplicar projeto como ponto de restauro base e correr `ansible-playbook playbooks/site.yml`.

### [2026-12-19] — Criação das Configurações de Rede, Playbooks Ansible e Scripts Auxiliares
- **Autor:** Guilherme
- **Branch:** `guilherme` / `main`
- **Objetivo:** Preparar toda a base de código de infraestrutura (Netplan, router, Ansible e scripts) pronta a executar no laboratório VirtualBox.
- **O que foi feito:**
  - Criados os ficheiros Netplan para as 4 VMs (`network/netplan/*.yaml`), script de NAT/UFW do router (`network/router-setup.sh`) e guia passo a passo (`network/README.md`).
  - Criada a estrutura completa de automatização em `ansible/`: `ansible.cfg`, `inventory.ini`, `group_vars/all.yml`, templates Jinja2 (`zabbix_agent2.conf.j2`, `snmpd.conf.j2`, `nginx_lab.conf.j2`, `index.html.j2`) e 5 playbooks idempotentes (`01_base_network.yml` a `04_monitoring.yml` + `site.yml`).
  - Criados os scripts auxiliares em `scripts/`: `stress_test.sh`, `zabbix_api_report.py` e `backup_zabbix.sh`.
- **Próximos passos:**
  - Criar as 4 VMs Ubuntu Server 24.04 LTS no VirtualBox, aplicar os ficheiros de `network/`, tirar o Snapshot `01-base-rede` e correr `ansible-playbook playbooks/site.yml`.

### [2026-12-07] — Definição da Arquitetura, Stack Tecnológica e Plano Completo
- **Autor:** Guilherme
- **Branch:** `main` / `guilherme`
- **Objetivo:** Definir todas as ferramentas, topologia da rede, plano por sprints e divisão de tarefas entre Guilherme e Gonçalo.
- **O que foi feito:**
  - Escolhida a stack técnica: **Zabbix 7.0 LTS** (PostgreSQL + Nginx), **Ansible**, **VirtualBox 7.x** e **Ubuntu Server 24.04 LTS**.
  - Projetada a topologia de 4 VMs (~4.5 GB RAM no total) com 2 sub-redes (`10.10.10.0/24` e `10.10.20.0/24`) interligadas por `router-gw`.
  - Atualizado [GUIAO.md](GUIAO.md) com plano detalhado em 4 Sprints, estrutura de pastas Ansible, scripts auxiliares, estrutura do relatório LaTeX e guião da demonstração.
  - Atualizadas as *Decisões Técnicas* em [LOGS.md](LOGS.md).
- **Próximos passos:**
  - Iniciar **Sprint 1**: instalar VirtualBox, descarregar ISO do Ubuntu Server 24.04 LTS, criar as 4 VMs e configurar a rede + `router-gw`.

### [2026-12-07] — Inicialização do Projeto e Repositório
- **Autor:** Guilherme
- **Branch:** `main`
- **Objetivo:** Estruturar o repositório GitHub, criar o guião de trabalho, o ficheiro de logs e configurar as branches de cada elemento do grupo.
- **O que foi feito:**
  - Leitura e análise do enunciado oficial (`TP.pdf`).
  - Inicialização do repositório Git local e ligação ao remoto `https://github.com/GuilhermeFerreira80/Network-Management-Lab`.
  - Criação de `GUIAO.md`, `LOGS.md`, `README.md` e `.gitignore`.
  - Criação e push das branches `main`, `guilherme` e `goncalo`.

---

### Template para Novas Entradas (copiar e colar acima das entradas existentes)

```markdown
### [AAAA-MM-DD] — Título curto da sessão
- **Autor:** Guilherme / Gonçalo / Ambos
- **Branch:** `guilherme` / `goncalo` / `main`
- **Objetivo:** O que se pretendia alcançar nesta sessão.
- **O que foi feito:**
  - Tarefa 1
  - Tarefa 2
- **Ficheiros / Comandos relevantes:**
  - `caminho/ficheiro`
- **Próximos passos:**
  - Próxima tarefa a realizar
```

---

## 4. Problemas Encontrados e Soluções (Base para Secção 8.d do Relatório)

Registar aqui todos os erros, bloqueios de rede, problemas de permissões, falhas de SNMP/agentes ou bugs de playbooks Ansible, juntamente com a causa e a solução aplicada.

| ID | Data | Fase / Componente | Problema Encontrado | Causa | Solução Aplicada |
|---|---|---|---|---|---|
| P01 | *AAAA-MM-DD* | *Ex.: Rede / SNMP / Ansible* | *Descrição breve do erro ou sintoma* | *Causa raiz identificada* | *Como foi resolvido (comandos/configuração)* |

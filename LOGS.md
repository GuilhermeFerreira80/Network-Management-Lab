# Logs do Trabalho Prático — Gestão de Redes (2026/2027)

Este ficheiro serve como **diário de bordo** do grupo (**Guilherme Ferreira** e **Gonçalo**) para registar o progresso, decisões técnicas e problemas/soluções.  
A secção de **Problemas Encontrados e Soluções** servirá diretamente de base para o ponto **8.d** do relatório final em LaTeX.

---

## 1. Estado Geral por Sprint / Fase

| Fase / Sprint | Estado | Responsável(eis) | Notas |
|---|---|---|---|
| Setup do Repositório & Branches | Concluído | Guilherme | Repo ligado ao GitHub com branches `main`, `guilherme` e `goncalo` |
| Planeamento e Arquitetura | Concluído | Guilherme & Gonçalo | Stack definida: Zabbix 7.0 LTS + Ansible + VirtualBox + 4 VMs Ubuntu 24.04 |
| Sprint 1 — Infraestrutura e Rede (4 VMs) | Pendente | Guilherme & Gonçalo | Criar VMs, 2 sub-redes, `router-gw` e Snapshot `01-base-rede` |
| Sprint 2 — Zabbix 7.0 LTS & Monitorização | Pendente | Guilherme & Gonçalo | Server, Agent 2, SNMPv3, dashboards, alertas e auto-remediação |
| Sprint 3 — Automatização Ansible & Scripts | Pendente | Guilherme & Gonçalo | Playbooks idempotentes + scripts de teste/API/backup |
| Sprint 4 — Relatório LaTeX & Demonstração | Pendente | Guilherme & Gonçalo | Escrita impessoal no Overleaf + ensaio da demo |

---

## 2. Decisões Técnicas

- **Ferramenta de Gestão de Redes (NMS):** Zabbix 7.0 LTS (com PostgreSQL 16 + Nginx + PHP-FPM)
- **Modos de Monitorização:** Zabbix Agent 2 (ativo/passivo), SNMPv3 (`authPriv`), Agentless (ICMP, HTTP Web Scenarios)
- **Ferramenta de Automatização:** Ansible (nó de controlo instalado em `nms-server`)
- **Hypervisor:** Oracle VirtualBox 7.x *(alternativa: VMware Workstation Pro / Proxmox VE)*
- **Sistema Operativo das VMs:** Ubuntu Server 24.04 LTS (minimal, sem GUI)
- **Topologia de Rede (2 sub-redes + router Linux):**
  - Gestão (`intnet-mgmt`): `10.10.10.0/24` (`router-gw`: `.1`, `nms-server`: `.10`)
  - Serviços (`intnet-srv`): `10.10.20.0/24` (`router-gw`: `.1`, `srv-web`: `.10`, `srv-db`: `.20`)
  - Acesso Host-Only (`vboxnet0`): `192.168.56.10/24` em `nms-server` (acesso ao Zabbix Web UI)
- **Notificações / Alertas:** Webhook Discord ou Telegram
- **Scripts Auxiliares:** `stress_test.sh` (Bash), `zabbix_api_report.py` (Python 3), `backup_zabbix.sh` (Bash)

---

## 3. Registo de Sessões de Trabalho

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

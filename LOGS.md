# Logs do Trabalho Prático — Gestão de Redes (2026/2027)

Este ficheiro serve como **diário de bordo** do grupo (**Guilherme Ferreira** e **Gonçalo**) para registar o progresso, decisões técnicas e problemas/soluções.  
A secção de **Problemas Encontrados e Soluções** servirá diretamente de base para o ponto **8.d** do relatório final em LaTeX.

---

## 1. Estado Geral por Sprint / Fase

| Fase / Sprint | Estado | Responsável(eis) | Notas |
|---|---|---|---|
| Setup do Repositório & Branches | Concluído | Guilherme | Repo ligado ao GitHub com branches `main`, `guilherme` e `goncalo` |
| Planeamento e Arquitetura | Concluído | Guilherme & Gonçalo | Stack definida: Zabbix 7.0 LTS + Ansible + VirtualBox + 4 VMs Ubuntu 24.04 |
| Sprint 1 — Infraestrutura e Rede (4 VMs) | Concluído | Guilherme & Gonçalo | Projeto `TP-GR-Network-Management-Lab` no GNS3 Server: `R1-Core`, `SW1-Mgmt`, `SW2-Serv` + 3 VMs Ubuntu 24.04 |
| Sprint 2 — Zabbix 7.0 LTS & Monitorização | Concluído | Guilherme & Gonçalo | Frontend configurado, 6 hosts registados via API (SNMPv3 + Agent 2 + Web Scenario) e `zabbix_api_report.py` validado |
| Sprint 3 — Automatização Ansible & Scripts | Concluído | Guilherme & Gonçalo | `site.yml` validado (`failed=0`, `nms-server` idempotente `changed=0`) + scripts prontos |
| Sprint 4 — Relatório LaTeX & Demonstração | Em curso | Guilherme & Gonçalo | Relatório LaTeX base criado em `relatorio/main.tex` + `referencias.bib`; falta inserir screenshots e ensaiar demo |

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
| P01 | 2026-12-19 | Sprint 1 / GNS3 QEMU | Consola Telnet em branco nas VMs Ubuntu originais (`Ubuntu_Cloud`) | Disco `GNS3_2026-disk1.vdi` não tinha consola série (`ttyS0`) ativa | Criado template `Ubuntu-24.04-LTS-Cloud` com imagem oficial Ubuntu 24.04 Cloud e ISO `cloud-init` (`lab-cloud-init.iso`) |
| P02 | 2026-12-19 | Sprint 3 / Disco VMs | Erro `No space left on device` ao instalar Ansible e pacotes base | Imagem Ubuntu Cloud tem disco virtual inicial de 3.5 GB | Expandido o disco virtual `hda` (+12 GB -> 14 GB) via API GNS3 (`resize_disk`); `cloud-init`/`growpart` expandiu `/` automaticamente no arranque |
| P03 | 2026-12-19 | Sprint 3 / Ansible UFW | Playbook `01_base_network.yml` bloqueava na ativação do UFW via `shell` | `ufw --force enable` em tarefa shell interferia com a sessão SSH ativa | Substituído pelo módulo nativo `community.general.ufw` (`state: enabled`) após permitir a porta `22/tcp` |
| P04 | 2026-12-19 | Sprint 2 / SNMPv3 Cisco | `snmpget` de `nms-server` (`10.10.10.10`) para `SW2-Serv` (`10.10.20.2`) dava *Timeout* | Cisco IOU L2 tem `ip routing` ativo por omissão, ignorando `ip default-gateway` em tráfego entre sub-redes | Adicionado `no ip routing` em `SW2-Serv` (mantendo `ip default-gateway 10.10.20.1`) e gravado com `write memory` |

# Guião Completo do Trabalho Prático — Gestão de Redes (2026/2027)

**Instituição:** Instituto Superior de Engenharia de Coimbra (ISEC — IPC)  
**Departamento:** Departamento de Engenharia Informática e Sistemas (DEIS)  
**Unidade Curricular:** Gestão de Redes  
**Grupo:** Guilherme Ferreira & Gonçalo  
**Repositório:** [Network-Management-Lab](https://github.com/GuilhermeFerreira80/Network-Management-Lab)

---

## 1. Stack Tecnológica Definida (Melhores Ferramentas)

Esta stack foi escolhida por ser **100% open-source** (sem limites trial de 30 dias), padrão na indústria, leve em recursos (corre num portátil com 8–16 GB RAM) e por cobrir todos os requisitos do enunciado ([TP.pdf](TP.pdf)).

| Componente | Ferramenta Escolhida | Porquê esta escolha? |
|---|---|---|
| **Gestão de Redes (NMS)** | **Zabbix 7.0 LTS** | Referida diretamente no enunciado; suporta agentes (Agent 2), SNMPv2c/v3, agentless (ICMP/HTTP/TCP), auto-discovery, triggers, alertas, mapas de rede, auto-remediação e API REST. |
| **Base de Dados (NMS)** | **PostgreSQL 16** | Excelente desempenho com Zabbix 7.0 LTS, robusta e amplamente usada em produção. |
| **Servidor Web (NMS)** | **Nginx + PHP-FPM** | Leve, rápido e fácil de automatizar com Ansible. |
| **Automatização** | **Ansible** | Recomendada no enunciado; *agentless* (usa apenas SSH), declarativa (YAML), idempotente e com suporte excelente para Linux e Zabbix (`community.zabbix`). |
| **Hypervisor** | **Oracle VirtualBox 7.x** *(ou VMware Workstation Pro)* | Gratuito, multiplataforma, excelente gestão de **Snapshots** e redes internas/Host-Only. *(Alternativa para portáteis com pouca RAM: Proxmox VE em pen USB de 128 GB, conforme ponto 6 do enunciado).* |
| **SO das VMs** | **Ubuntu Server 24.04 LTS** | Sem interface gráfica (baixo consumo de RAM), suporte oficial de pacotes Zabbix 7.0 LTS e longa duração (LTS). |
| **Alertas** | **Discord ou Telegram (Webhook)** | Configuração rápida, demonstração visual imediata no telemóvel/PC durante a apresentação (sem precisar de servidor SMTP complexo). |
| **Scripting** | **Bash + Python 3** | Scripts de simulação de falhas/carga (`stress-ng`, `iperf3`), backups e consulta à API JSON-RPC do Zabbix. |
| **Relatório** | **LaTeX (Overleaf)** | Obrigatório pelo enunciado (template do Moodle, escrita impessoal). |

---

## 2. Arquitetura e Topologia da Rede Própria

Para criar uma rede genuína de autoria própria com valor pedagógico em Gestão de Redes, o laboratório usa **2 sub-redes** interligadas por um **Router Linux** (`router-gw`), permitindo testar routing, firewall e monitorização **SNMPv3** nas interfaces de rede.

```text
                       [ Internet (NAT) ]
                               │
                        (enp0s3 - NAT)
                      ┌────────┴────────┐
                      │    router-gw    │  Ubuntu 24.04 (512 MB RAM)
                      │  Routing + UFW  │  SNMPv3 (snmpd)
                      │    + NAT        │
                      └─┬─────────────┬─┘
      (enp0s8 - intnet-mgmt)       (enp0s9 - intnet-srv)
        10.10.10.1/24                 10.10.20.1/24
              │                             │
     ┌────────┴────────┐           ┌────────┴──────────────────┐
     │   nms-server    │           │                           │
     │  10.10.10.10    │    ┌──────┴──────┐             ┌──────┴──────┐
     │  Zabbix 7.0 LTS │    │   srv-web   │             │   srv-db    │
     │  PostgreSQL 16  │    │ 10.10.20.10 │             │ 10.10.20.20 │
     │  Ansible Ctrl   │    │ Nginx + App │             │  MariaDB    │
     │  (+ Host-Only   │    │ Zabbix Ag.2 │             │ Zabbix Ag.2 │
     │  192.168.56.10) │    │   SNMPv3    │             │   SNMPv3    │
     └─────────────────┘    └─────────────┘             └─────────────┘
              │
     [ Browser do Host ]
     http://192.168.56.10/zabbix
```

### Especificação das Máquinas Virtuais (Total: ~4.5 GB RAM)

| VM | Hostname | vCPU | RAM | Disco | Interfaces de Rede (VirtualBox) | IP Estático | Papel / Serviços |
|---|---|---|---|---|---|---|---|
| **Router** | `router-gw` | 1 | 512 MB | 10 GB | `NIC1`: NAT<br>`NIC2`: Internal (`intnet-mgmt`)<br>`NIC3`: Internal (`intnet-srv`) | DHCP (NAT)<br>`10.10.10.1/24`<br>`10.10.20.1/24` | IP Forwarding, NAT/Masquerade, Firewall (`ufw`), `snmpd` (SNMPv3) |
| **NMS + Ansible** | `nms-server` | 2 | 2048 MB | 20 GB | `NIC1`: Internal (`intnet-mgmt`)<br>`NIC2`: Host-Only (`vboxnet0`) | `10.10.10.10/24` (GW `.1`)<br>`192.168.56.10/24` | Zabbix 7.0 Server, Nginx, PostgreSQL, Zabbix Agent 2, **Ansible Control Node** |
| **Web Server** | `srv-web` | 1 | 1024 MB | 12 GB | `NIC1`: Internal (`intnet-srv`) | `10.10.20.10/24` (GW `.1`) | Nginx (página de teste + `/stub_status`), Zabbix Agent 2, `snmpd` (SNMPv3) |
| **DB Server** | `srv-db` | 1 | 1024 MB | 12 GB | `NIC1`: Internal (`intnet-srv`) | `10.10.20.20/24` (GW `.1`) | MariaDB (BD de teste), Zabbix Agent 2, `snmpd` (SNMPv3) |

> **Dica de Ouro (Snapshots):** Assim que as 4 VMs tiverem IP estático, conectividade validada e acesso SSH por chave a partir do `nms-server`, tirar o **Snapshot `01-base-rede`** em todas as VMs. Isso permite reverter tudo em 10 segundos para testar os playbooks Ansible do zero!

---

## 3. Plano de Execução por Sprints

### Sprint 1 — Infraestrutura Base e Rede Virtualizada
**Objetivo:** Ter as 4 VMs criadas, a rede com 2 sub-redes a comunicar entre si e acesso SSH sem password a partir do `nms-server`.

- [ ] Instalar VirtualBox 7.x e descarregar a ISO do **Ubuntu Server 24.04 LTS**.
- [ ] Criar a rede Host-Only (`192.168.56.0/24`, sem DHCP ou com IP estático `.10` no `nms-server`).
- [ ] Instalar 1 VM base Ubuntu Server 24.04 LTS (utilizador `labadmin`, OpenSSH Server ativo) e **clonar** para criar as 4 VMs (`router-gw`, `nms-server`, `srv-web`, `srv-db`), regenerando endereços MAC e hostnames.
- [ ] Configurar Netplan (`/etc/netplan/00-installer-config.yaml`) em cada VM com os IPs estáticos da tabela acima.
- [ ] No `router-gw`:
  - Ativar IP forwarding (`net.ipv4.ip_forward=1`).
  - Configurar NAT/Masquerade (`iptables`/`ufw`) para que `10.10.10.0/24` e `10.10.20.0/24` tenham acesso à Internet.
  - Configurar regras de firewall permitindo gestão a partir de `10.10.10.10` (SSH `22`, Zabbix Agent `10050`, SNMP `161/udp`) e respostas para Zabbix Server (`10051`).
- [ ] Testar conectividade fim-a-fim (`ping`, `traceroute`, `ip route`, acesso à Internet a partir de `srv-web` e `srv-db`).
- [ ] Gerar par de chaves SSH em `nms-server` (`ssh-keygen -t ed25519`) e distribuir (`ssh-copy-id`) para `router-gw`, `srv-web` e `srv-db`, configurando `sudo` sem password para o utilizador Ansible.
- [ ] **Criar Snapshot `01-base-rede`** nas 4 VMs.
- [ ] Registar passos, problemas e soluções em [LOGS.md](LOGS.md).

---

### Sprint 2 — Instalação, Configuração e Exploração do Zabbix 7.0 LTS
**Objetivo:** Dominar a ferramenta, configurar todos os modos de monitorização e criar alertas + dashboards.

- [ ] Instalar **Zabbix 7.0 LTS** em `nms-server` (PostgreSQL 16 + Zabbix Server + Zabbix Frontend Nginx + Zabbix Agent 2).
- [ ] Aceder à interface Web a partir do host em `http://192.168.56.10/zabbix` e concluir o wizard inicial.
- [ ] Configurar os **3 tipos de monitorização** na rede:
  1. **Via Agente (Zabbix Agent 2):** Instalar em `srv-web` e `srv-db`; aplicar templates *Linux by Zabbix agent*, *Nginx by Zabbix agent* e *MySQL/MariaDB by Zabbix agent 2*.
  2. **Via SNMPv3 (`authPriv` com SHA + AES):** Configurar `snmpd` em `router-gw`, `srv-web` e `srv-db`; monitorizar interfaces de rede, largura de banda (bits/s), pacotes descartados/erros, uptime e tabelas SNMP.
  3. **Agentless (ICMP / HTTP / TCP):** Configurar *ICMP Ping* para todos os nós e *Web Scenarios* (HTTP check) para monitorizar disponibilidade e tempo de resposta do site em `srv-web`.
- [ ] Explorar funcionalidades avançadas:
  - [ ] **Low-Level Discovery (LLD):** Observar a descoberta automática das placas de rede (`enp0s3`, `enp0s8`, `enp0s9`) e partições de disco.
  - [ ] **Network Discovery:** Configurar regra de descoberta automática na sub-rede `10.10.20.0/24`.
  - [ ] **Alertas em tempo real:** Configurar Media Type **Discord** (ou **Telegram**) para receber notificações quando um serviço cai ou CPU > 80%.
  - [ ] **Auto-remediação (Remote Command):** Configurar uma Action no Zabbix para reiniciar automaticamente o serviço `nginx` em `srv-web` se este ficar em baixo (grande destaque na demonstração!).
  - [ ] **Dashboard & Mapa de Topologia:** Criar um dashboard executivo com estado dos hosts, tráfego do `router-gw`, CPU/RAM dos servidores, alertas ativos e mapa gráfico da rede.
- [ ] **Criar Snapshot `02-zabbix-completo`** nas 4 VMs.
- [ ] Recolher screenshots limpos para o relatório e atualizar [LOGS.md](LOGS.md).

---

### Sprint 3 — Automatização com Ansible e Scripts Auxiliares
**Objetivo:** Transformar toda a instalação e configuração em código reproduzível, idempotente e versionado no GitHub.

- [ ] Instalar Ansible em `nms-server` (`sudo apt install ansible`).
- [ ] Criar a estrutura do projeto Ansible na pasta `ansible/` do repositório:
  ```text
  ansible/
  ├── ansible.cfg
  ├── inventory.ini
  ├── group_vars/
  │   └── all.yml              # Variáveis comuns (IP Zabbix, credenciais SNMPv3, etc.)
  ├── playbooks/
  │   ├── 01_base_network.yml  # NTP (chrony), pacotes base, /etc/hosts, firewall
  │   ├── 02_zabbix_server.yml # PostgreSQL, Zabbix 7.0 Server + Web + Nginx
  │   ├── 03_services.yml      # Nginx em srv-web, MariaDB em srv-db
  │   ├── 04_monitoring.yml    # Zabbix Agent 2 + SNMPv3 (snmpd) em todos os alvos
  │   └── site.yml             # Playbook mestre que importa todos por ordem
  └── templates/
      ├── zabbix_agent2.conf.j2
      └── snmpd.conf.j2
  ```
- [ ] Validar conectividade Ansible (`ansible all -m ping`).
- [ ] Executar `ansible-playbook playbooks/site.yml` **a partir do Snapshot `01-base-rede`** para comprovar deploy 100% automatizado.
- [ ] Correr o playbook uma **segunda vez** e confirmar **idempotência** (`changed=0`).
- [ ] Criar os **scripts auxiliares** na pasta `scripts/`:
  - [ ] `scripts/stress_test.sh`: Gera carga controlada de CPU/RAM (`stress-ng`), tráfego entre sub-redes (`iperf3`) ou para o `nginx` para testar alertas.
  - [ ] `scripts/zabbix_api_report.py`: Script Python que autentica na API JSON-RPC do Zabbix e imprime/exporta (JSON/CSV) o estado dos hosts e problemas ativos.
  - [ ] `scripts/backup_zabbix.sh`: Backup da base de dados PostgreSQL e ficheiros `/etc/zabbix/` com rotação por data.
- [ ] **Criar Snapshot `03-ansible-validado`** nas 4 VMs.

---

### Sprint 4 — Relatório Final (LaTeX) e Apresentação
**Objetivo:** Entregar um relatório técnico exemplar (estilo relatório de estágio) e uma demonstração ao vivo sem falhas.

#### Estrutura do Relatório (LaTeX no Overleaf — **escrita estritamente impessoal**)
1. **Capa, Resumo, Índice, Lista de Figuras/Tabelas e Glossário de Acrónimos** (NMS, SNMP, MIB, OID, ICMP, LLD, VM, SSH, YAML, LTS, FCAPS, NAT, HTTP, API).
2. **Introdução:** Contexto de Gestão de Redes, objetivos do trabalho, metodologia e estrutura do documento.
3. **Fundamentação Teórica e Escolha das Ferramentas:** Conceito de gestão de redes (modelo **FCAPS** — *Fault, Configuration, Accounting, Performance, Security*), comparação breve entre Zabbix, Nagios e LibreNMS e justificação da escolha do Zabbix 7.0 LTS e Ansible.
4. **Arquitetura e Configuração da Rede:** Topologia das 2 sub-redes, tabela de endereçamento IP, configuração do hypervisor (VirtualBox), routing/firewall no `router-gw` e serviços instalados.
5. **Instalação, Configuração e Funcionamento do Zabbix:** Arquitetura interna (Server, Pollers, Trappers, History Syncer, DB, Frontend), Agent 2 (ativo vs. passivo), SNMPv3, LLD, triggers, alertas e auto-remediação.
6. **Automatização com Ansible e Scripts:** Arquitetura do Ansible, inventário, playbooks, validação de idempotência e funcionamento dos scripts criados (`stress_test.sh`, `zabbix_api_report.py`, `backup_zabbix.sh`).
7. **Testes, Resultados e Análise:** Evidências de monitorização, simulação de falhas, disparo de alertas e recuperação automática.
8. **Problemas Encontrados e Soluções:** Compilação estruturada dos registos de [LOGS.md](LOGS.md).
9. **Relevância e Análise Crítica da Ferramenta:** Importância do Zabbix na gestão moderna de redes (enquadramento FCAPS) e avaliação crítica (curva de aprendizagem, facilidade de instalação, escalabilidade e utilidade) — escrita em 3.ª pessoa.
10. **Conclusão e Trabalho Futuro:** Síntese dos resultados alcançados e possíveis extensões (ex.: Zabbix Proxy, TLS nos agentes, integração Grafana).
11. **Bibliografia / Referências:** Documentação oficial Zabbix 7.0, Ansible Docs, RFC 3411–3418 (SNMPv3), página SLAC NMTF.

#### Guião da Apresentação e Demonstração ao Vivo (10–15 min)
1. **Slides (5 min):** Arquitetura da rede, porquê Zabbix + Ansible, problemas/soluções e conclusões.
2. **Demo Parte 1 — Ansible (3 min):** Mostrar `inventory.ini` e correr um playbook (ex.: `04_monitoring.yml`) provando execução automatizada/idempotência.
3. **Demo Parte 2 — Zabbix em Ação (4 min):** Mostrar o Dashboard, tráfego SNMPv3 do `router-gw` e correr `stress_test.sh` para gerar carga ou parar o `nginx` em `srv-web` -> mostrar o alerta no Zabbix + Discord/Telegram e a auto-remediação a levantar o serviço.
4. **Plano B:** Ter um vídeo curto gravado previamente com a demonstração completa caso haja algum imprevisto técnico na sala.

---

## 4. Divisão de Tarefas (Guilherme & Gonçalo)

| Sprint / Tarefa | Guilherme (`branch: guilherme`) | Gonçalo (`branch: goncalo`) |
|---|---|---|
| **Sprint 1 — Rede & VMs** | Criação das VMs, configuração Netplan e routing/UFW no `router-gw` | Configuração dos serviços base (`srv-web` Nginx e `srv-db` MariaDB) + chaves SSH |
| **Sprint 2 — Zabbix** | Configuração SNMPv3 (`router-gw` + servidores), mapas de topologia e Web Scenarios | Instalação Zabbix 7.0 LTS, Zabbix Agent 2, templates, dashboards, alertas e auto-remediação |
| **Sprint 3 — Ansible & Scripts** | Playbooks `01_base_network.yml`, `04_monitoring.yml` e script `stress_test.sh` | Playbooks `02_zabbix_server.yml`, `03_services.yml` e scripts `zabbix_api_report.py` / `backup_zabbix.sh` |
| **Sprint 4 — Relatório & Demo** | Capítulos: Introdução, Rede, Ansible, Problemas/Soluções | Capítulos: Zabbix (Instalação/Funcionamento), Testes/Resultados, Análise Crítica, Conclusão |
| **Revisão Final** | Revisão conjunta (estilo impessoal, acrónimos, bibliografia e ensaio da demo) | Revisão conjunta (estilo impessoal, acrónimos, bibliografia e ensaio da demo) |

---

## 5. Regras Git do Grupo

1. Trabalhar sempre na respetiva branch (`guilherme` ou `goncalo`).
2. Antes de começar uma sessão: `git pull origin main`.
3. Fazer commits claros e registar cada sessão e problema encontrado em [LOGS.md](LOGS.md).
4. Integrar em `main` apenas código/playbooks/documentação testados.

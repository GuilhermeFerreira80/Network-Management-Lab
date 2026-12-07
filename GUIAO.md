# Guião do Trabalho Prático — Gestão de Redes (2026/2027)

**Instituição:** Instituto Superior de Engenharia de Coimbra (ISEC — IPC)  
**Departamento:** Departamento de Engenharia Informática e Sistemas (DEIS)  
**Unidade Curricular:** Gestão de Redes  
**Grupo:** Guilherme Ferreira & Gonçalo  
**Repositório:** [Network-Management-Lab](https://github.com/GuilhermeFerreira80/Network-Management-Lab)

---

## 1. Objetivos do Trabalho

De acordo com o enunciado ([TP.pdf](TP.pdf)), este trabalho prático tem como objetivos:

1. Adquirir prática na utilização de **ferramentas de Gestão de Redes**, **hypervisors**, **gestão de máquinas virtuais** e **criação de scripts**.
2. Projetar e configurar uma **rede própria** em ambiente virtualizado.
3. Instalar, configurar e explorar em profundidade uma **ferramenta de gestão/monitorização de redes** robusta (ex.: Zabbix, Nagios, Cacti, LibreNMS) — ou um estudo comparativo de 3 a 4 ferramentas mais simples.
4. Estudar e implementar **automatização de tarefas** (ex.: **Ansible**) aplicada à instalação e configuração da ferramenta e dos agentes/serviços na rede.
5. Elaborar um **relatório técnico final em LaTeX** (estilo impessoal, preparação para relatório de estágio).
6. Realizar uma **apresentação final com demonstração prática** do ambiente em funcionamento.

---

## 2. Organização do Trabalho em Grupo e Git

- **`main`**: Branch principal (versão estável, documentação final, playbooks validados e relatório revisto).
- **`guilherme`**: Branch de trabalho do Guilherme.
- **`goncalo`**: Branch de trabalho do Gonçalo.

### Regras de colaboração
1. Trabalhar sempre na respetiva branch (`guilherme` ou `goncalo`) e fazer commits pequenos e descritivos.
2. Antes de começar uma sessão, sincronizar com `main` (`git pull origin main` / merge ou rebase).
3. Registar cada sessão de trabalho e todos os problemas/soluções em [LOGS.md](LOGS.md).
4. Integrar alterações estáveis em `main` via Pull Request ou merge revisto por ambos.

---

## 3. Fases do Guião

### Fase 1 — Planeamento e Escolhas Técnicas
- [ ] Consultar a lista de ferramentas sugerida: `http://www.slac.stanford.edu/xorg/nmtf/nmtf-tools.html`.
- [ ] **Escolher a ferramenta principal** (recomendação: **Zabbix**, **Nagios** ou **LibreNMS**; evitar ferramentas demasiado simples).
- [ ] **Escolher o Hypervisor** (ex.: VirtualBox, VMware Workstation, Proxmox VE, KVM/QEMU; se houver limitação de RAM no portátil, considerar arranque de hypervisor numa pen USB de 128 GB conforme indicado no enunciado).
- [ ] **Definir o SO das VMs** (ex.: Ubuntu Server / Debian / Rocky Linux para servidor, agentes e router/serviços).
- [ ] **Desenhar a topologia da rede** (sub-redes, endereçamento IP, gateways, DNS/DHCP, servidores e clientes a monitorizar).
- [ ] Registar todas as decisões finais na secção *Decisões Técnicas* de [LOGS.md](LOGS.md).

---

### Fase 2 — Construção do Laboratório e Configuração da Rede
- [ ] Criar as máquinas virtuais no hypervisor escolhido com recursos adequados (CPU, RAM, disco e placas de rede).
- [ ] Configurar a rede virtual (ex.: rede interna/Host-Only + NAT para acesso à Internet durante instalações).
- [ ] Atribuir endereços IP estáticos e hostnames a todas as máquinas da topologia.
- [ ] Validar conectividade entre todas as máquinas (`ping`, `traceroute`, `ss`/`netstat`, resolução DNS).
- [ ] Configurar serviços reais nos nós da rede para tornar a monitorização útil (ex.: servidor Web Nginx/Apache, base de dados, SSH, serviço SNMP `snmpd`).
- [ ] **Criar snapshots** limpos das VMs após a configuração base da rede (essencial para testes repetíveis e recuperação rápida antes da apresentação).

#### Sugestão de topologia base (ajustar conforme decisão do grupo)
| Máquina (VM) | Função | Rede / IP (exemplo) | Serviços / Agentes |
|---|---|---|---|
| `nms-server` | Servidor da ferramenta de gestão (ex.: Zabbix Server + Web + DB) | `192.168.56.10/24` | Ferramenta NMS, DB, Web UI |
| `ansible-ctrl` | Nó de controlo de automatização (pode coincidir com `nms-server` ou host) | `192.168.56.11/24` | Ansible, SSH keys |
| `srv-web` | Servidor de aplicação monitorizado | `192.168.56.20/24` | Nginx/Apache, Agente NMS, SNMP |
| `srv-db` / `srv-files` | Segundo servidor monitorizado | `192.168.56.21/24` | MariaDB/Samba, Agente NMS, SNMP |
| `router-gw` (opcional) | Router / Firewall Linux ou pfSense/OPNsense | `192.168.56.1/24` | Routing, SNMP, Firewall |

---

### Fase 3 — Instalação, Configuração e Estudo da Ferramenta
- [ ] Documentar o processo manual inicial (ou validar os passos antes de automatizar):
  - Pré-requisitos, dependências, base de dados, servidor web e daemon principal.
- [ ] Configurar a recolha de dados nos hosts da rede:
  - [ ] Monitorização via **Agente** (ex.: Zabbix Agent / NRPE) — CPU, RAM, disco, processos, serviços.
  - [ ] Monitorização via **SNMP** (v2c e/ou v3) — interfaces de rede, tráfego, uptime, MIBs/OIDs.
  - [ ] Monitorização **Agentless** — ICMP Ping, HTTP/HTTPS, portas TCP.
- [ ] Explorar funcionalidades avançadas da ferramenta:
  - [ ] Templates e descoberta automática (Auto-discovery / LLD).
  - [ ] Triggers / Thresholds e **Alertas** (ex.: e-mail, Telegram/Discord/Slack ou script de notificação).
  - [ ] Dashboards, gráficos em tempo real e mapas de topologia.
  - [ ] Ações automáticas de remediação (ex.: reiniciar um serviço em baixo).
- [ ] **Perceber o funcionamento interno**:
  - Como os dados são recolhidos (polling vs. trapping, ativo vs. passivo).
  - Arquitetura interna (servidor, base de dados, frontend, proxy se aplicável).
  - Impacto de desempenho e segurança (ex.: SNMPv3 vs. v2c, TLS nos agentes).
- [ ] Realizar testes de simulação de falhas (parar um serviço, gerar carga de CPU/rede, desligar interface) e recolher capturas de ecrã para o relatório.

---

### Fase 4 — Automatização com Ansible (e Scripts)
- [ ] Configurar acesso SSH por chave pública do nó de controlo para todas as VMs geridas.
- [ ] Estruturar o diretório `ansible/` no repositório:
  - `inventory.ini` (ou `hosts.yml`) com grupos de máquinas (`nms_servers`, `monitored_hosts`, etc.).
  - `ansible.cfg` com configurações base.
  - Playbooks / Roles modulares:
    - [ ] Playbook de configuração base da rede/sistema (pacotes, NTP, firewall, utilizadores).
    - [ ] Playbook de instalação e configuração do servidor da ferramenta de gestão.
    - [ ] Playbook de instalação e configuração dos agentes e `snmpd` nos hosts monitorizados.
    - [ ] (Opcional) Scripts auxiliares (Bash/Python) para backups, testes de carga ou registo automático de hosts via API.
- [ ] Testar a **idempotência** dos playbooks (correr duas vezes e garantir `changed=0` na segunda execução).
- [ ] Testar num snapshot limpo de VM para comprovar que a instalação fica 100% automatizada.

---

### Fase 5 — Relatório Final (LaTeX / Overleaf)
- [ ] Obter o template LaTeX disponibilizado no Moodle e configurar o projeto no Overleaf (e/ou guardar o código-fonte `.tex` em `relatorio/`).
- [ ] **Regra obrigatória de escrita:** Texto estritamente **impessoal** (não usar 1.ª pessoa do singular nem do plural — ex.: usar *"Foi configurado..."*, *"Verificou-se que..."* em vez de *"Configurámos..."* ou *"Eu instalei..."*).
- [ ] Garantir a inclusão de todos os elementos obrigatórios do enunciado:
  - [ ] Capa e resumo
  - [ ] **Índice** (geral, figuras e tabelas)
  - [ ] **Glossário de acrónimos** (SNMP, NMS, VM, SSH, ICMP, OID, MIB, YAML, etc.)
  - [ ] **Introdução** (enquadramento, objetivos e estrutura do relatório)
  - [ ] **Processo de instalação e configuração da rede** (diagrama de topologia, tabela de IPs, serviços)
  - [ ] **Processo de instalação e configuração da ferramenta** (arquitetura, passos, screenshots)
  - [ ] **Funcionamento da ferramenta** (mecanismos de recolha, protocolos, dashboards, alertas)
  - [ ] **Automatização de tarefas** (estudo do Ansible, estrutura dos playbooks e validação)
  - [ ] **Problemas encontrados e soluções usadas** (retirado diretamente de [LOGS.md](LOGS.md))
  - [ ] **Relevância/Importância da ferramenta na gestão de redes** (enquadramento no modelo FCAPS, vantagens operacionais)
  - [ ] **Análise crítica / Opinião sobre a ferramenta** (facilidade de uso, instalação, configuração e utilidade — redigida de forma impessoal)
  - [ ] **Conclusão**
  - [ ] **Bibliografia / Referências** (documentação oficial, RFCs, livros, site SLAC)

---

### Fase 6 — Apresentação e Demonstração Final
- [ ] Preparar slides concisos (arquitetura, demonstração, Ansible, problemas/soluções, conclusões).
- [ ] Preparar o ambiente de demonstração com **snapshots prontos**:
  - Snapshot 1: VMs limpas prontas para demonstrar um playbook Ansible a configurar um agente/serviço.
  - Snapshot 2: Ambiente completo a correr com métricas reais no dashboard.
- [ ] Ensaiar uma simulação de falha ao vivo (ex.: parar Nginx num servidor e mostrar o alerta a disparar no dashboard).
- [ ] Gravar um pequeno vídeo de backup da demonstração (para o caso de falhas técnicas na sala).

---

## 4. Sugestão de Divisão de Tarefas (Guilherme & Gonçalo)

| Área | Responsável Principal | Apoio / Revisão |
|---|---|---|
| Setup do repositório Git, topologia e rede das VMs | Guilherme | Gonçalo |
| Instalação e exploração da ferramenta de gestão (servidor + dashboards/alertas) | Gonçalo | Guilherme |
| Configuração de agentes, SNMP e serviços nos hosts monitorizados | Guilherme | Gonçalo |
| Automatização com Ansible (playbooks, inventário e testes em snapshot limpo) | Ambos (dividir servidor vs. agentes) | Revisão mútua |
| Registo contínuo em `LOGS.md` (sessões e problemas/soluções) | Ambos | — |
| Relatório LaTeX e Apresentação | Ambos (dividir capítulos e revisão impessoal) | Revisão final conjunta |

---

## 5. Estrutura Sugerida de Pastas do Repositório

```text
Network-Management-Lab/
├── README.md          # Visão geral do projeto e guia rápido
├── GUIAO.md           # Este guião de trabalho passo a passo
├── LOGS.md            # Diário de bordo, decisões técnicas e problemas/soluções
├── TP.pdf             # Enunciado oficial do trabalho prático
├── docs/              # Diagramas de topologia, screenshots, notas
├── ansible/           # Inventários, playbooks e roles Ansible
├── scripts/           # Scripts auxiliares (Bash/Python)
└── relatorio/         # Ficheiros LaTeX (.tex, .bib, imagens) e apresentação
```

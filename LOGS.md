# Logs do Trabalho Prático — Gestão de Redes (2026/2027)

Este ficheiro serve como **diário de bordo** do grupo (**Guilherme Ferreira** e **Gonçalo**) para registar o progresso, decisões técnicas e problemas/soluções.  
A secção de **Problemas Encontrados e Soluções** servirá diretamente de base para o ponto **8.d** do relatório final em LaTeX.

---

## 1. Estado Geral por Fase

| Fase | Estado | Responsável(eis) | Notas |
|---|---|---|---|
| Setup do Repositório & Branches | Concluído | Guilherme | Repo criado, `GUIAO.md`, `LOGS.md` e branches `guilherme` e `goncalo` |
| Fase 1 — Planeamento e Escolhas Técnicas | Em curso | Guilherme & Gonçalo | Definir ferramenta principal, hypervisor e topologia |
| Fase 2 — Construção da Rede e VMs | Pendente | — | — |
| Fase 3 — Ferramenta de Gestão de Redes | Pendente | — | — |
| Fase 4 — Automatização (Ansible / Scripts) | Pendente | — | — |
| Fase 5 — Relatório Final (LaTeX) | Pendente | — | — |
| Fase 6 — Apresentação e Demonstração | Pendente | — | — |

---

## 2. Decisões Técnicas

Preencher à medida que o grupo fechar cada decisão na Fase 1:

- **Ferramenta de Gestão de Redes escolhida:** *(A definir — ex.: Zabbix / Nagios / LibreNMS)*
- **Ferramenta de Automatização:** Ansible
- **Hypervisor:** *(A definir — ex.: VirtualBox / VMware / Proxmox)*
- **Sistema Operativo das VMs:** *(A definir — ex.: Ubuntu Server 24.04 LTS / Debian 12)*
- **Sub-rede(s) do Laboratório:** *(A definir — ex.: `192.168.56.0/24`)*

---

## 3. Registo de Sessões de Trabalho

### [2026-12-07] — Inicialização do Projeto e Repositório
- **Autor:** Guilherme
- **Branch:** `main`
- **Objetivo:** Estruturar o repositório GitHub, criar o guião de trabalho, o ficheiro de logs e configurar as branches de cada elemento do grupo.
- **O que foi feito:**
  - Leitura e análise do enunciado oficial (`TP.pdf`).
  - Inicialização do repositório Git local e ligação ao remoto `https://github.com/GuilhermeFerreira80/Network-Management-Lab`.
  - Criação de `GUIAO.md` com plano faseado alinhado com todos os requisitos do enunciado.
  - Criação de `LOGS.md` para acompanhamento do trabalho e registo de problemas/soluções.
  - Criação de `README.md` e `.gitignore`.
  - Criação das branches `guilherme` e `goncalo` a partir de `main`.
- **Próximos passos:**
  - Reunir Guilherme e Gonçalo para escolher a ferramenta de gestão de redes, o hypervisor e desenhar a topologia inicial (Fase 1).

---

### Template para Novas Entradas (copiar e colar acima desta linha)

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

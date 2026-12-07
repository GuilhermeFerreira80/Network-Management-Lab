# Network-Management-Lab

Repositório do Trabalho Prático da unidade curricular de **Gestão de Redes (2026/2027)** — Departamento de Engenharia Informática e Sistemas (DEIS), Instituto Superior de Engenharia de Coimbra (ISEC — IPC).

## Grupo
- **Guilherme Ferreira** — branch [`guilherme`](../../tree/guilherme)
- **Gonçalo** — branch [`goncalo`](../../tree/goncalo)

## Documentação Principal
- [TP.pdf](TP.pdf) — Enunciado oficial do trabalho prático
- [GUIAO.md](GUIAO.md) — Guião faseado do projeto (planeamento, laboratório, ferramenta NMS, Ansible, relatório LaTeX e demonstração)
- [LOGS.md](LOGS.md) — Diário de bordo, decisões técnicas e registo de problemas/soluções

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

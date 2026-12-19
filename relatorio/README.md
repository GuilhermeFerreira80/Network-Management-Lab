# Relatório Final em LaTeX (Overleaf)

Este diretório contém a estrutura completa do relatório final em **português impessoal** (sem 1.ª pessoa), alinhada com todos os requisitos do enunciado ([TP.pdf](../TP.pdf)):

- [main.tex](main.tex) — Documento principal com capa, resumo, índices, **glossário de acrónimos**, 8 capítulos completos (incluindo os problemas reais `P01`–`P04` resolvidos no laboratório) e bibliografia.
- [referencias.bib](referencias.bib) — Referências bibliográficas em formato BibTeX.

## Como usar no Overleaf
1. Criar um novo projeto no Overleaf (ou usar o template oficial disponibilizado no Moodle e colar o conteúdo das secções de `main.tex` e `referencias.bib`).
2. Criar uma pasta `figuras/` no projeto Overleaf e adicionar as capturas de ecrã:
   - `topologia_gns3.png` (topologia do projeto no GNS3)
   - `zabbix_dashboard.png` (dashboard com os 5 hosts e métricas)
   - `zabbix_snmp_traffic.png` (gráfico de tráfego SNMPv3 no `R1-Core`)
   - `ansible_idempotencia.png` (saída de `ansible-playbook playbooks/site.yml` com `changed=0`)
3. Descomentar os blocos `\begin{figure}...\end{figure}` em `main.tex` e compilar com `pdfLaTeX`.

# GuardAI AppSec - Agente de Cibersegurança

## Sobre o projeto

Projeto desenvolvido para o desafio da DIO, com base no DIO Agent.

O objetivo foi criar uma especialização em análise de vulnerabilidades utilizando arquivos de instruções e conhecimento, sem treinar um modelo de IA.

## O que foi desenvolvido

- Skill vulnerability-analysis para análise de vulnerabilidades.
- Base de conhecimento com fundamentos de segurança.
- Persona especializada em AppSec.
- AGENTS.md com instruções gerais do agente.
- Exemplo Python com SQL Injection e versão corrigida.
- Documentação da análise de risco e de um cenário Ubuntu.

## Melhoria escolhida

A melhoria foi padronizar a análise de vulnerabilidades.

O GuardAI deve entender o contexto, identificar a falha, avaliar impacto, probabilidade e severidade, recomendar correções e explicar como validá-las.

## SQL Injection

O arquivo examples/app_vulnerable.py demonstra uma consulta SQL construída por concatenação de texto.

O arquivo examples/app_fixed.py apresenta a correção utilizando consulta parametrizada.

A comparação foi documental, sem execução dos códigos.

## Como utilizar

A especialização foi preparada para integração ao DIO Agent original.

Para utilizar, é necessário abrir o projeto em um harness compatível, como o Hermes, e carregar os arquivos da skill, persona e conhecimento.

Neste projeto, o Hermes não foi instalado e o agente não foi executado.

## Limitações

- Nenhum teste de intrusão foi realizado.
- Nenhum servidor real foi analisado.
- Os exemplos Python foram utilizados para análise estática.
- Os cenários documentados representam comportamentos esperados.

## Conclusão

O projeto demonstra como um agente pode ser especializado por meio de arquivos Markdown.

A principal aprendizagem foi a importância de compreender o contexto, avaliar riscos e orientar correções antes de recomendar ações.

## Referências

DIO Agent: https://github.com/digitalinnovationone/dio-agent
OWASP: https://owasp.org/
CWE-89: https://cwe.mitre.org/data/definitions/89.html
MITRE ATT&CK T1190: https://attack.mitre.org/techniques/T1190/

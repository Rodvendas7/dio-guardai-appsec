# Análise de SQL Injection - GuardAI AppSec

## Objetivo

Analisar um exemplo de SQL Injection em Python e demonstrar como corrigir a vulnerabilidade.

## Vulnerabilidade

O arquivo examples/app_vulnerable.py constrói uma consulta SQL concatenando diretamente o valor informado pelo usuário.

Essa prática pode permitir SQL Injection.

Classificação: CWE-89.

## Avaliação de risco

Impacto: potencialmente alto, dependendo dos dados e permissões.

Probabilidade: depende da exposição e dos controles existentes.

Severidade: não determinada sem avaliação completa do ambiente.

## Correção

O arquivo examples/app_fixed.py utiliza uma consulta parametrizada.

O marcador ? separa os dados fornecidos pelo usuário da estrutura SQL.

## Validação

A comparação foi realizada por análise estática do código.

Para confirmar a correção em uma aplicação real, seriam necessários testes autorizados.

Nenhum código foi executado neste projeto.

## Referências

OWASP SQL Injection Prevention Cheat Sheet
CWE-89 - SQL Injection
MITRE ATT&CK T1190 - Exploit Public-Facing Application

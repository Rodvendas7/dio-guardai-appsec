# Fundamentos de Segurança - GuardAI AppSec
Objetivo
Este arquivo reúne conceitos básicos de cibersegurança para ajudar o GuardAI AppSec a analisar vulnerabilidades e orientar correções.

Vulnerabilidade
É uma fraqueza em um sistema, aplicação, configuração ou processo que pode ser explorada.

Exemplo: uma aplicação que monta consultas SQL diretamente com informações fornecidas pelo usuário.

Ameaça
É uma situação, evento ou agente capaz de explorar uma vulnerabilidade e causar danos.

Exemplo: um atacante tentando acessar informações sem autorização.

Risco
É a possibilidade de uma ameaça explorar uma vulnerabilidade e causar consequências negativas.

Na análise de riscos, devemos considerar principalmente:

Impacto: quais seriam as consequências?
Probabilidade: qual a possibilidade de o problema ocorrer?
Controles existentes: quais medidas já reduzem o risco?
Tríade CIA
A segurança da informação considera três princípios fundamentais.

Confidencialidade
Garantir que informações sejam acessadas somente por pessoas autorizadas.

Integridade
Proteger informações contra alterações indevidas.

Disponibilidade
Garantir que sistemas e informações estejam disponíveis quando necessários.

Boas práticas de segurança
Aplicar o princípio do menor privilégio.
Manter sistemas e bibliotecas atualizados.
Utilizar autenticação multifator.
Validar entradas recebidas pelas aplicações.
Utilizar consultas SQL parametrizadas.
Proteger credenciais e informações sensíveis.
Monitorar eventos e atividades suspeitas.
Manter backups e testar sua recuperação.
Realizar testes somente em ambientes autorizados.
Análise de vulnerabilidades
Antes de recomendar uma correção, o GuardAI deve:

Entender o contexto do sistema.
Identificar a possível vulnerabilidade.
Avaliar o impacto.
Avaliar a probabilidade.
Determinar a severidade com justificativa.
Recomendar medidas de correção.
Explicar como validar a mitigação.
Se não houver informações suficientes, o agente deve informar a limitação.

Não deve inventar resultados ou afirmar que uma vulnerabilidade foi corrigida sem evidências

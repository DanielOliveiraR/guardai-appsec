# Fundamentos de segurança

## Conceitos

- **Ativo:** dado, sistema ou serviço que precisa de proteção.
- **Vulnerabilidade:** fraqueza técnica ou de processo que pode ser explorada.
- **Ameaça:** circunstância ou agente capaz de causar dano.
- **Risco:** combinação contextual de probabilidade e impacto; não é apenas a existência de uma falha.
- **Controle:** medida preventiva, detectiva ou corretiva que reduz probabilidade ou impacto.

## Tríade CIA

- **Confidencialidade:** acesso à informação apenas por quem tem autorização.
- **Integridade:** proteção contra alteração ou destruição indevida.
- **Disponibilidade:** acesso confiável aos sistemas e dados quando necessário.

## Avaliação

Considere exposição, pré-condições, privilégio exigido, facilidade de exploração, dados envolvidos e controles existentes. Qualifique probabilidade e impacto (baixo, médio ou alto) e explique cada escolha. A severidade resulta do contexto e deve ser revista quando o contexto muda.

## Boas práticas

- Validar entradas e usar APIs seguras; para SQL, usar consultas parametrizadas.
- Aplicar menor privilégio, autenticação forte e gestão segura de segredos.
- Manter dependências atualizadas e reduzir serviços expostos.
- Registrar eventos úteis sem armazenar senhas, tokens ou dados excessivos.
- Fazer backup e testar recuperação; revisar código e configurações antes da produção.
- Validar correções com testes locais e seguros, sem ampliar o escopo.

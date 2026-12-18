# GuardAI - análise defensiva de vulnerabilidades

Uma especialização em português para orientar o DIO Agent/Hermes na revisão segura de código. O pacote combina uma skill em Markdown, fundamentos de segurança e um protótipo local de análise estática. Não treina modelos nem explora sistemas.

## O que foi criado

- `skills/vulnerability-analysis/SKILL.md`: roteiro para contextualizar, avaliar e orientar correções.
- `skills/vulnerability-analysis/README.md`: finalidade e uso da skill.
- `agent/knowledge/security-basics.md`: vulnerabilidade, ameaça, risco, CIA e boas práticas.
- `agent/persona.md`: trecho para orientar a postura do agente.
- `AGENTS.md`: tabela de ativação da skill.
- `app_vulnerable.py` e `app_secure.py`: demonstração local de SQL injection e correção com consulta parametrizada.
- `guardai_scan.py`: verificador estático local de alguns padrões comuns em Python.

## Como usar

### Revisar a especialização no DIO Agent

Use estes arquivos como complemento do repositório base DIO Agent. Copie as pastas `skills/` e `agent/` e incorpore as entradas de `AGENTS.md` aos arquivos correspondentes. O harness Hermes/DIO Agent deve ser instalado segundo a documentação oficial do projeto base. Abra o terminal na raiz do projeto antes de iniciar o agente.

### Reproduzir a falha local

```bash
python app_vulnerable.py
```

No campo de usuário, use somente o teste fictício indicado no terminal: `' OR '1'='1' --`. A aplicação usa SQLite em memória, não abre portas e não guarda dados. Compare com:

```bash
python app_secure.py
```

Na versão corrigida, a consulta parametrizada trata a entrada como dado. Não use os exemplos contra aplicações reais.

### Rodar o protótipo de análise

```bash
python guardai_scan.py .
```

O verificador lê arquivos `.py` dentro do caminho informado, ignora diretórios comuns de dependências e imprime achados estruturados em JSON. Ele não envia arquivos, não executa o código analisado e pode produzir falsos positivos ou deixar de encontrar problemas.

## Formato de análise proposto

Para cada achado, o agente deve registrar: ativo e escopo; evidência mínima; vulnerabilidade e impacto; probabilidade; severidade; incerteza; correção sugerida; forma segura de validar. As notas são qualitativas e devem vir acompanhadas dos motivos. Não executar comandos em rede sem escopo e autorização explícitos.

## Mapeamento ATT&CK

Uma SQL injection em aplicação exposta pode se relacionar a **T1190 - Exploit Public-Facing Application** quando explorada para obter acesso inicial. O mapeamento depende do contexto; uma falha local de demonstração, por si só, não prova atividade adversária nem acesso inicial. Consulte a descrição oficial: <https://attack.mitre.org/techniques/T1190/>.

## Limitações e próximos passos

Este é um protótipo determinístico e uma especialização documental. Não substitui revisão humana, SAST profissional, testes de integração ou o agente/harness DIO. A demonstração não foi executada em um ambiente Hermes neste pacote, e nenhuma captura foi fabricada. Depois de executar, adicione capturas próprias em `images/` e registre o ambiente e os resultados.

## Referências

- Repositório base DIO Agent: <https://github.com/digitalinnovationone/dio-agent>
- OWASP SQL Injection Prevention: <https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html>
- MITRE ATT&CK T1190: <https://attack.mitre.org/techniques/T1190/>

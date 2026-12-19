# Evidencias

Capturas da conversa real com o DIO Agent especializado, rodando numa sessao
local do harness, na pasta deste projeto.

| Arquivo | O que mostra |
|---|---|
| `01-analise-codigo-vulneravel.png` | O agente carrega a skill e analisa o `exemplos/app_vulneravel.py`, apontando o SQL Injection |
| `02-classificacao-e-formato-padrao.png` | Classificacao (OWASP A03, CWE-89, MITRE ATT&CK T1190) e a analise no formato padrao (impacto, probabilidade, severidade) |
| `03-agente-pergunta-contexto.png` | Diante de um servidor Ubuntu de laboratorio, o agente pergunta o contexto antes de sugerir qualquer comando |
| `04-validacao-da-correcao.png` | Nova analise confirmando que o SQL Injection foi mitigado no `exemplos/app_corrigido.py` |

# Exemplos de laboratorio

Codigo didatico para testar a skill de analise de vulnerabilidades. Tudo roda
localmente, com um SQLite em memoria criado pelo proprio script.

| Arquivo | O que mostra |
|---|---|
| `app_vulneravel.py` | Login com SQL Injection (entrada concatenada na consulta) |
| `app_corrigido.py` | Mesmo login com consulta parametrizada (falha mitigada) |

```bash
python3 app_vulneravel.py   # veja o ataque ' OR '1'='1 autenticar sem a senha
python3 app_corrigido.py    # o mesmo ataque agora e bloqueado
```

Use apenas em ambiente proprio e de laboratorio. Ver a skill em
`skills/vulnerability-analysis/`.

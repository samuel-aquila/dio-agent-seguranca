# Fundamentos de segurança da informação

Base de conhecimento para a skill de análise de vulnerabilidades. Reúne os conceitos que o agente usa para conduzir uma análise com vocabulário correto.

## Vulnerabilidade, ameaça e risco

Três termos que são confundidos com frequência:

- **Vulnerabilidade:** uma fraqueza no sistema que pode ser explorada (ex.: um login que monta SQL juntando o que o usuário digitou).
- **Ameaça:** o agente ou evento que pode explorar a vulnerabilidade (ex.: um atacante que envia entrada maliciosa).
- **Risco:** a combinação da probabilidade de a ameaça explorar a vulnerabilidade com o impacto que isso causaria. Em resumo: **risco = probabilidade x impacto**.

Mitigar segurança é, quase sempre, reduzir um desses fatores: fechar a vulnerabilidade, dificultar a ameaça ou limitar o impacto.

## A tríade CIA (confidencialidade, integridade, disponibilidade)

O objetivo da segurança da informação é proteger três propriedades:

- **Confidencialidade:** só quem tem autorização acessa o dado. Quebrada por vazamento, roubo de credenciais, exposição indevida.
- **Integridade:** o dado não é alterado de forma indevida. Quebrada por adulteração, injeção de dados, falha de validação.
- **Disponibilidade:** o dado e o serviço estão acessíveis quando necessários. Quebrada por ransomware, negação de serviço (DoS), falha de infraestrutura.

Ao analisar uma falha, pergunte sempre qual das três propriedades ela ameaça. Muitas falhas afetam mais de uma.

## Avaliação de risco: impacto, probabilidade e severidade

Para padronizar as análises:

- **Impacto** (baixo / médio / alto): o que um atacante conseguiria se explorasse a falha. Vazar o banco inteiro é impacto alto; expor uma informação pública é baixo.
- **Probabilidade** (baixa / média / alta): quão fácil é explorar. Uma falha explorável sem autenticação, com ferramentas comuns, tem probabilidade alta.
- **Severidade** (baixa / média / alta / crítica): a leitura final, combinando impacto e probabilidade. Impacto alto com probabilidade alta tende a crítica.

## Referências que dão vocabulário profissional

- **OWASP Top 10:** a lista das categorias de risco mais comuns em aplicações web. Útil para classificar a falha. Ex.: SQL Injection está em "Injection".
- **CWE (Common Weakness Enumeration):** catálogo de tipos de fraqueza. Ex.: SQL Injection é a CWE-89.
- **MITRE ATT&CK:** base de táticas e técnicas de atacantes, útil para descrever como uma falha seria usada em um ataque real.
- **CVSS:** padrão para pontuar a severidade de vulnerabilidades de 0 a 10. Bom para aprofundar depois do formato simples (baixo/médio/alto).

## Boas práticas de defesa (gerais)

- **Validação e tratamento de entrada:** nunca confie no que vem do usuário. Para banco de dados, use **consultas parametrizadas** (prepared statements), nunca concatenação de strings.
- **Menor privilégio:** cada conta e serviço com o mínimo de acesso necessário.
- **Defesa em camadas:** não depender de uma única proteção.
- **Senhas e segredos:** armazenar senhas com hash forte (ex.: bcrypt/argon2), nunca em texto puro; manter segredos fora do código.
- **Autenticação multifator (MFA):** reduz o impacto de credenciais vazadas.
- **Atualizações:** corrigir sistemas e dependências; vulnerabilidade conhecida e sem correção é alvo fácil.
- **Mínima superfície de exposição:** não expor à internet o que pode ficar em rede interna; firewall controlando entrada e saída.
- **Registro e monitoramento:** logar eventos de segurança e observar anomalias.
- **DevSecOps:** levar a análise de segurança para dentro do fluxo de desenvolvimento, revisando cada mudança antes da produção.

## Exemplo recorrente: SQL Injection

Acontece quando a aplicação monta uma consulta SQL concatenando a entrada do usuário. Um atacante envia uma entrada que muda a lógica da consulta (ex.: um valor que faz a condição de login ser sempre verdadeira), e consegue burlar a autenticação ou ler dados que não deveria.

- **Categoria OWASP:** Injection. **CWE:** 89.
- **Tríade afetada:** confidencialidade e integridade (e, em casos de dano, disponibilidade).
- **Correção:** consultas parametrizadas, em que os valores do usuário vão como parâmetros e nunca como parte do texto da consulta. Os exemplos em `exemplos/` mostram a versão vulnerável e a corrigida.

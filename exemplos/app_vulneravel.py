#!/usr/bin/env python3
"""
EXEMPLO DE LABORATORIO - CODIGO VULNERAVEL (NAO USE EM PRODUCAO)

Login que monta a consulta SQL concatenando o que o usuario digitou.
Serve para a skill de analise de vulnerabilidades demonstrar um
SQL Injection (OWASP: Injection / CWE-89) e, em seguida, a correcao.

O banco e um SQLite local criado pelo proprio script, so para a demo.
"""

import sqlite3


def criar_banco() -> sqlite3.Connection:
    con = sqlite3.connect(":memory:")
    con.execute("CREATE TABLE usuarios (id INTEGER, usuario TEXT, senha TEXT)")
    con.execute("INSERT INTO usuarios VALUES (1, 'admin', 'super-secreta')")
    con.commit()
    return con


def login(con: sqlite3.Connection, usuario: str, senha: str) -> bool:
    # FALHA: a entrada do usuario vira parte do texto da consulta.
    # Uma entrada como  ' OR '1'='1  quebra a logica e autentica sem a senha.
    consulta = (
        "SELECT * FROM usuarios "
        f"WHERE usuario = '{usuario}' AND senha = '{senha}'"
    )
    print(f"[SQL executado] {consulta}")
    return con.execute(consulta).fetchone() is not None


if __name__ == "__main__":
    con = criar_banco()

    print("== Tentativa legitima ==")
    print("Acesso:", login(con, "admin", "super-secreta"), "\n")

    print("== Tentativa com senha errada ==")
    print("Acesso:", login(con, "admin", "chute"), "\n")

    print("== Ataque de SQL Injection (sem saber a senha) ==")
    print("Acesso:", login(con, "admin", "' OR '1'='1"))

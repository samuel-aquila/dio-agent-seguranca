#!/usr/bin/env python3
"""
EXEMPLO DE LABORATORIO - CODIGO CORRIGIDO

Mesma tela de login, agora com CONSULTA PARAMETRIZADA. Os valores do
usuario vao como parametros (?) e nunca como parte do texto da consulta,
o que neutraliza o SQL Injection do app_vulneravel.py.

Correcao recomendada para a falha CWE-89 (OWASP: Injection).
"""

import sqlite3


def criar_banco() -> sqlite3.Connection:
    con = sqlite3.connect(":memory:")
    con.execute("CREATE TABLE usuarios (id INTEGER, usuario TEXT, senha TEXT)")
    con.execute("INSERT INTO usuarios VALUES (1, 'admin', 'super-secreta')")
    con.commit()
    return con


def login(con: sqlite3.Connection, usuario: str, senha: str) -> bool:
    # CORRECAO: a consulta tem placeholders (?) e os valores do usuario
    # viajam separados, como parametros. O banco os trata como dado,
    # nunca como comando, entao a entrada maliciosa deixa de ter efeito.
    consulta = "SELECT * FROM usuarios WHERE usuario = ? AND senha = ?"
    return con.execute(consulta, (usuario, senha)).fetchone() is not None


if __name__ == "__main__":
    con = criar_banco()

    print("== Tentativa legitima ==")
    print("Acesso:", login(con, "admin", "super-secreta"), "\n")

    print("== Tentativa com senha errada ==")
    print("Acesso:", login(con, "admin", "chute"), "\n")

    print("== Mesmo ataque de SQL Injection de antes ==")
    print("Acesso:", login(con, "admin", "' OR '1'='1"), "(agora bloqueado)")

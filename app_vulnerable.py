"""Intentionally vulnerable, in-memory SQL injection teaching example."""

import sqlite3


def main() -> None:
    db = sqlite3.connect(":memory:")
    db.execute("CREATE TABLE users (username TEXT, password TEXT)")
    db.execute("INSERT INTO users VALUES ('demo', 'fake-only')")
    username = input("Usuário de demonstração (teste: ' OR '1'='1' --): ")
    # Deliberately unsafe: untrusted input is concatenated into SQL.
    query = "SELECT username FROM users WHERE username = '" + username + "'"
    row = db.execute(query).fetchone()
    print("Acesso demonstrativo concedido" if row else "Acesso negado")
    db.close()


if __name__ == "__main__":
    main()

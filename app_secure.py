"""Safe counterpart: parameterized SQLite query and in-memory fake data."""

import sqlite3


def main() -> None:
    db = sqlite3.connect(":memory:")
    db.execute("CREATE TABLE users (username TEXT, password TEXT)")
    db.execute("INSERT INTO users VALUES (?, ?)", ("demo", "fake-only"))
    username = input("Usuário de demonstração: ")
    row = db.execute(
        "SELECT username FROM users WHERE username = ?", (username,)
    ).fetchone()
    print("Acesso demonstrativo concedido" if row else "Acesso negado")
    db.close()


if __name__ == "__main__":
    main()

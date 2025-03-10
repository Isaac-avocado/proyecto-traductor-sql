# static_table.py

# Tabla de palabras reservadas (lexema: (símbolo, id))
SQL_KEYWORDS = {
    "SELECT": ("s", 10),
    "FROM": ("f", 11),
    "WHERE": ("w", 12),
    "IN": ("n", 13),
    "AND": ("y", 14),
    "OR": ("o", 15),
    "CREATE": ("c", 16),
    "TABLE": ("t", 17),
    "CHAR": ("h", 18),
    "NUMERIC": ("u", 19),
    "NOT": ("e", 20),
    "NULL": ("g", 21),
    "CONSTRAINT": ("b", 22),
    "KEY": ("k", 23),
    "PRIMARY": ("p", 24),
    "FOREIGN": ("j", 25),
    "REFERENCES": ("l", 26),
    "INSERT": ("m", 27),
    "INTO": ("q", 28),
    "VALUES": ("v", 29)
}

# Tabla de delimitadores (delimitador: id)
SQL_DELIMITERS = {
    ",": 50,
    ".": 51,
    "(": 52,
    ")": 53,
    "'": 54,
    ";": 55
}

# Tabla de operadores aritméticos (operador: id)
SQL_OPERATORS = {
    "+": 70,
    "-": 71,
    "*": 72,
    "/": 73
}

# Tabla de constantes (tipo de constante: id)
SQL_CONSTANTS = {
    "d": 61,  # Numérico
    "a": 62   # Alfanumérico
}

# Tabla de operadores relacionales (operador: id)
SQL_RELATIONAL_OPERATORS = {
    ">": 81,
    "<": 82,
    "=": 83,
    ">=": 84,
    "<=": 85
}

# static_table.py

# Tabla de palabras reservadas (lexema: (símbolo, id))
SQL_KEYWORDS = {
    "SELECT": (10),
    "FROM": (11),
    "WHERE": (12),
    "IN": (13),  # Asegúrate de que IN esté definido aquí
    "AND": (14),
    "OR": (15),
    "CREATE": (16),
    "TABLE": (17),
    "CHAR": (18),
    "NUMERIC": (19),
    "NOT": (20),
    "NULL": (21),
    "CONSTRAINT": (22),
    "KEY": (23),
    "PRIMARY": (24),
    "FOREIGN": (25),
    "REFERENCES": (26),
    "INSERT": (27),
    "INTO": (28),
    "VALUES": (29)
}

# Tabla de delimitadores (delimitador: id)
SQL_DELIMITERS = {
    ",": 50,
    #".": 51,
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

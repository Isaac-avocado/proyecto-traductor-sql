GRAMMAR = {
    "S": [[10, "CAMPOS", 11, "TABLAS", "CONDICION"]],  # SELECT CAMPOS FROM TABLAS CONDICION
    "CAMPOS": [[30, "MAS"], [20]],  # ID MAS | *
    "MAS": [[40, 30, "MAS"], ["ε"]],  # COMA ID MAS | ε
    "TABLAS": [[30, "MAS_TABLAS"]],  # ID MAS_TABLAS
    "MAS_TABLAS": [[40, 30, "MAS_TABLAS"], ["ε"]],  # COMA ID MAS_TABLAS | ε
    "CONDICION": [[12, "EXPRESION"], ["ε"]],  # WHERE EXPRESION | ε
    "EXPRESION": [[30, "OPERADOR", "VALOR", "MAS_EXPRESIONES"]],  # ID OPERADOR VALOR MAS_EXPRESIONES
    "OPERADOR": [[81], [82], [83], [84], [85]],  # > | < | = | >= | <=
    "VALOR": [[61], [62]],  # NUMERO | CADENA
    "MAS_EXPRESIONES": [[14, "EXPRESION"], [15, "EXPRESION"], ["ε"]],  # AND EXPRESION | OR EXPRESION | ε
}

# Tabla sintáctica para el parser predictivo
PARSING_TABLE = {
    ("S", "SELECT"): ["SELECT", "CAMPOS", "FROM", "TABLA"],
    ("CAMPOS", "*"): ["*"],
    ("CAMPOS", "ID"): ["LISTA"],
    ("LISTA", "ID"): ["ID", "MAS"],
    ("MAS", "COMA"): ["COMA", "ID", "MAS"],
    ("MAS", "FROM"): ["ε"],
    ("TABLA", "ID"): ["ID"],
}

# syntactic_table.py

# Representación de la Tabla Sintáctica del DML como diccionario
# La clave es una tupla (estado_actual, entrada), y el valor es el nuevo estado

SINTAX_TABLE = {
    # SELECT statement
    ("S", 10): [10, "CAMPOS", 11, "TABLAS", "CONDICION"],  # SELECT -> SELECT CAMPOS FROM TABLAS CONDICION

    # CAMPOS puede ser un identificador (ID) o un asterisco (*)
    ("CAMPOS", 30): [30, "MAS"],  # ID -> ID MAS
    ("CAMPOS", 20): [20],  # * -> *

    # MAS puede ser una lista de identificadores separados por comas o vacío
    ("MAS", 40): [40, 30, "MAS"],  # COMA -> COMA ID MAS
    ("MAS", 11): ["ε"],  # FROM -> ε (fin de la lista de campos)

    # TABLAS puede ser un identificador (ID) seguido de más tablas separadas por comas
    ("TABLAS", 30): [30, "MAS_TABLAS"],  # ID -> ID MAS_TABLAS

    # MAS_TABLAS puede ser una lista de tablas separadas por comas o vacío
    ("MAS_TABLAS", 40): [40, 30, "MAS_TABLAS"],  # COMA -> COMA ID MAS_TABLAS
    ("MAS_TABLAS", 12): ["ε"],  # WHERE -> ε (fin de la lista de tablas)

    # CONDICION puede ser una cláusula WHERE o vacío
    ("CONDICION", 12): [12, "EXPRESION"],  # WHERE -> WHERE EXPRESION
    ("CONDICION", 55): ["ε"],  # ; -> ε (fin de la consulta)

    # EXPRESION es una condición lógica
    ("EXPRESION", 30): [30, "OPERADOR", "VALOR", "MAS_EXPRESIONES"],  # ID -> ID OPERADOR VALOR MAS_EXPRESIONES

    # OPERADOR puede ser cualquier operador relacional
    ("OPERADOR", 81): [81],  # > -> >
    ("OPERADOR", 82): [82],  # < -> <
    ("OPERADOR", 83): [83],  # = -> =
    ("OPERADOR", 84): [84],  # >= -> >=
    ("OPERADOR", 85): [85],  # <= -> <=

    # VALOR puede ser un número o una cadena
    ("VALOR", 61): [61],  # NUMERO -> NUMERO
    ("VALOR", 62): [62],  # CADENA -> CADENA

    # MAS_EXPRESIONES puede ser una lista de condiciones separadas por AND/OR o vacío
    ("MAS_EXPRESIONES", 14): [14, "EXPRESION"],  # AND -> AND EXPRESION
    ("MAS_EXPRESIONES", 15): [15, "EXPRESION"],  # OR -> OR EXPRESION
    ("MAS_EXPRESIONES", 55): ["ε"],  # ; -> ε (fin de la consulta)
}

# Nota:
# - Los números como `10`, `12`, `30`, etc., corresponden a los códigos de los tokens definidos en `static_table.py`.
# - `ε` representa una producción vacía (epsilon).


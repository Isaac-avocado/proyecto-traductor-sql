import re

class Parser:
    def __init__(self, lexemes):
        self.tokens = lexemes
        self.index = 0
        self.error = None

    def match(self, expected):
        if self.index < len(self.tokens) and self.tokens[self.index].upper() == expected:
            print(f"[DEBUG] Coincide con: {expected}")
            self.index += 1
            return True
        return False

    def current_token(self):
        return self.tokens[self.index] if self.index < len(self.tokens) else None

    def parse(self):
        # Comenzamos con la verificación de 'SELECT'
        if not self.match("SELECT"):
            self.error = "Error: se esperaba 'SELECT'"
            print(f"[ERROR] {self.error}")
            return False

        # Analizar columnas (al menos una)
        if not self.valid_identifier(self.current_token()):
            self.error = f"Error: nombre de columna inválido '{self.current_token()}'"
            print(f"[ERROR] {self.error}")
            return False
        print(f"[DEBUG] Columna válida: {self.current_token()}")
        self.index += 1

        while self.current_token() == ",":
            print(f"[DEBUG] Encontrado coma, esperando otra columna")
            self.index += 1
            if not self.valid_identifier(self.current_token()):
                self.error = f"Error: nombre de columna inválido '{self.current_token()}'"
                print(f"[ERROR] {self.error}")
                return False
            print(f"[DEBUG] Columna válida: {self.current_token()}")
            self.index += 1

        if not self.match("FROM"):
            self.error = "Error: se esperaba 'FROM'"
            print(f"[ERROR] {self.error}")
            return False

        if not self.valid_identifier(self.current_token()):
            self.error = "Error: nombre de tabla inválido"
            print(f"[ERROR] {self.error}")
            return False
        print(f"[DEBUG] Tabla válida: {self.current_token()}")
        self.index += 1

        if self.match("WHERE"):
            print(f"[DEBUG] Encontrado 'WHERE', analizando condición")

            # Esperamos: IDENTIFICADOR OPERADOR CONSTANTE
            if not self.valid_identifier(self.current_token()):
                self.error = f"Error: identificador inválido en WHERE '{self.current_token()}'"
                print(f"[ERROR] {self.error}")
                return False
            print(f"[DEBUG] Identificador válido en WHERE: {self.current_token()}")
            self.index += 1

            if not self.valid_operator(self.current_token()):
                self.error = f"Error: operador inválido en WHERE '{self.current_token()}'"
                print(f"[ERROR] {self.error}")
                return False
            print(f"[DEBUG] Operador válido en WHERE: {self.current_token()}")
            self.index += 1

            if not self.valid_constant(self.current_token()):
                self.error = f"Error: constante inválida en WHERE '{self.current_token()}'"
                print(f"[ERROR] {self.error}")
                return False
            print(f"[DEBUG] Constante válida en WHERE: {self.current_token()}")
            self.index += 1

        if self.current_token() != ";":
            self.error = "Error: falta ';' al final de la sentencia"
            print(f"[ERROR] {self.error}")
            return False

        print("[DEBUG] Sentencia SQL parseada correctamente.")
        return True

    def valid_identifier(self, token):
        # Verifica que el token sea un identificador válido (palabra que empieza con letra o guion bajo)
        return token is not None and re.match(r"^[a-zA-Z_][a-zA-Z0-9_]*$", token)

    def valid_operator(self, token):
        # Verifica que el token sea uno de los operadores válidos
        return token in ["=", "!=", "<", "<=", ">", ">="]

    def valid_constant(self, token):
        # Verifica que el token sea una constante válida (número o cadena entre comillas)
        return token is not None and (re.match(r"^\d+$", token) or re.match(r"^'.*'$", token))

    def get_error(self):
        return self.error

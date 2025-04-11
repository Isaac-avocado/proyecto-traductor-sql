class Parser:
    def __init__(self, tokens, parsing_table, grammar, start_symbol='S'):
        self.tokens = tokens
        self.parsing_table = parsing_table
        self.grammar = grammar
        self.start_symbol = start_symbol
        self.stack = [start_symbol]
        self.index = 0
        self.errors = []

    def current_token(self):
        if self.index < len(self.tokens):
            token_code = self.tokens[self.index][3]  # Código del token
            # Mapear identificadores (401-500) al código genérico 30
            if 400 <= token_code <= 500:
                return 30
            if 600 <= token_code <= 100:
                return 30
            return token_code
        return '$'  # Fin de entrada

    def parse(self):
        stack = [self.start_symbol]
        token_stream = [token[3] for token in self.tokens] + ['$']  # Añadimos EOF

        while stack:
            top = stack.pop()
            current = self.current_token()

            if top == current:  # Coincide el token actual con el tope de la pila
                self.index += 1
            elif top in self.grammar:  # Es un no terminal
                production = self.parsing_table.get((top, current))
                if production:
                    if production != ['ε']:
                        stack.extend(reversed(production))
                else:
                    self.errors.append(
                        f"Error de sintaxis: se esperaba algo diferente a '{current}' en la posición {self.index + 1}. "
                        f"Producción esperada: {self.grammar.get(top, 'desconocida')}")
                    return False
            else:  # Error de sintaxis
                self.errors.append(
                    f"Error de sintaxis: se esperaba '{top}' pero se encontró '{current}' en la posición {self.index + 1}.")
                return False

        if self.index == len(self.tokens):
            return True
        else:
            self.errors.append("Error: tokens restantes después del análisis.")
            return False

    def get_errors(self):
        return self.errors

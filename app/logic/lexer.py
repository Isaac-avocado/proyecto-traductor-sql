import re
from app.logic.static_table import (  # Cambiar a importación absoluta
    SQL_KEYWORDS,
    SQL_DELIMITERS,
    SQL_CONSTANTS,
    SQL_RELATIONAL_OPERATORS
)

class Lexer:
    def __init__(self, input_text):
        self.input_text = input_text
        self.tokens = []
        self.identifiers = {}
        self.constants = {}
        self.current_line = 1
        self.identifier_count = 401
        self.constant_count = 600

    def tokenize(self):
        """Tokeniza el texto de entrada y clasifica los tokens."""
        patterns = [
            (r"[A-Za-z_][A-Za-z0-9_#@]*", "IDENTIFIER"),
            (r"[0-9]+", "NUMBER"),
            (r"'[^']*'", "STRING"),
            (r"[+\-*/]", "OPERATOR"),
            (r"[<>=!]=?", "RELATIONAL_OPERATOR"),
            (r"[(),.;]", "DELIMITER"),
            (r"\s+", None),
        ]

        position = 0
        while position < len(self.input_text):
            match = None
            for pattern, token_type in patterns:
                regex = re.compile(pattern)
                match = regex.match(self.input_text, position)
                if match:
                    lexeme = match.group(0)
                    if token_type:
                        token_info = self.classify_token(lexeme, token_type)
                        if token_info:
                            self.tokens.append((self.current_line, lexeme, *token_info))
                    position = match.end()
                    break
            
            if not match:
                return f"⚠️ Error léxico en línea {self.current_line}, posición {position}: {self.input_text[position]}"
            
            if self.input_text[position - 1] == '\n':
                self.current_line += 1

        return None

    def classify_token(self, lexeme, default_type):
        """Clasifica el token en palabras reservadas, operadores, delimitadores, identificadores o constantes."""
        if lexeme.upper() in SQL_KEYWORDS:
            return "KEYWORD", SQL_KEYWORDS[lexeme.upper()]
        if lexeme in SQL_RELATIONAL_OPERATORS or lexeme in SQL_DELIMITERS:
            return "DELIMITER_OR_OPERATOR", lexeme
        if re.match(r"^[A-Za-z_][A-Za-z0-9_#@.]*$", lexeme):
            return self.add_identifier(lexeme)
        if re.match(r"^\d+$", lexeme):
            return self.add_constant(lexeme, "NUMBER")
        if re.match(r"^'.*'$", lexeme):
            return self.add_constant(lexeme, "STRING")
        return None

    def add_identifier(self, lexeme):
        """Añade un identificador a la tabla de identificadores si no existe."""
        if lexeme not in self.identifiers:
            self.identifiers[lexeme] = (self.identifier_count, self.current_line)
            self.identifier_count += 1
        return "IDENTIFIER", self.identifiers[lexeme][0]

    def add_constant(self, lexeme, constant_type):
        """Añade una constante a la tabla de constantes si no existe."""
        if lexeme not in self.constants:
            const_type = SQL_CONSTANTS["d"] if constant_type == "NUMBER" else SQL_CONSTANTS["a"]
            self.constants[lexeme] = (const_type, self.constant_count)
            self.constant_count += 1
        return "CONSTANT", self.constants[lexeme][1]

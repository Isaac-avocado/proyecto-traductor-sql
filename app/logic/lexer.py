import re
from logic.static_table import (
    SQL_KEYWORDS,
    SQL_DELIMITERS,
    SQL_OPERATORS,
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
        patterns = [
            (r"[A-Za-z_][A-Za-z0-9_#@]*", "IDENTIFIER"),  # Identificadores y palabras clave
            (r"[0-9]+", "NUMBER"),  # Constantes numéricas
            (r"'[^']*'", "STRING"),  # Cadenas de texto
            (r"[+\-*/]", "OPERATOR"),  # Operadores aritméticos
            (r"[<>=!]=?", "RELATIONAL_OPERATOR"),  # Operadores relacionales
            (r"[(),.;]", "DELIMITER"),  # Delimitadores
            (r"\s+", None),  # Espacios en blanco (ignorar)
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
                        if token_info:  # Verifica que no sea None
                            self.tokens.append((self.current_line, lexeme, *token_info))
                            print(f"Token agregado: Línea {self.current_line}, Lexema: '{lexeme}', Tipo: {token_info}")  # Depuración

                    position = match.end()
                    break
            
            if not match:
                return f"⚠️ Error léxico en línea {self.current_line}, posición {position}: {self.input_text[position]}"
                position += 1  # Evita bucles infinitos

            if self.input_text[position - 1] == '\n':
                self.current_line += 1

        return None  # No hay errores

    def classify_token(self, lexeme, default_type):
        """Clasifica el token en palabras reservadas, operadores, delimitadores, identificadores o constantes."""
    
        # Verificar si el identificador es una palabra reservada
        if lexeme.upper() in SQL_KEYWORDS:
            return ("KEYWORD", SQL_KEYWORDS[lexeme.upper()])
    
        # Verificar si el identificador es un operador relacional o delimitador
        elif lexeme in SQL_RELATIONAL_OPERATORS or lexeme in SQL_DELIMITERS:
            return ("DELIMITER_OR_OPERATOR", lexeme)
    
        # Si el lexema es un identificador válido (no reservado y contiene solo caracteres permitidos)
        elif re.match(r"^[A-Za-z_][A-Za-z0-9_#@.]*$", lexeme):
            # Ignorar identificadores si son palabras reservadas o si tienen símbolos no permitidos
            if lexeme.upper() not in SQL_KEYWORDS:  # Asegurarse que no sea una palabra clave
                return self.add_identifier(lexeme)
            else:
                return None  # Ignorarlo (no agregarlo a la lista de tokens)
    
        # Si es un número o una cadena, agregarlo a la tabla de constantes
        elif re.match(r"^\d+$", lexeme):
            return self.add_constant(lexeme, "NUMBER")
        elif re.match(r"^'.*'$", lexeme):
            return self.add_constant(lexeme, "STRING")
    
        # Si no es un identificador válido, operador o constante, lo ignoramos
        return None

    def add_identifier(self, lexeme):
        """Añade un identificador a la tabla de identificadores si no existe."""
        if lexeme not in self.identifiers:
            self.identifiers[lexeme] = (self.identifier_count, self.current_line)
            self.identifier_count += 1
        return ("IDENTIFIER", self.identifiers[lexeme][0])

    def add_constant(self, lexeme, constant_type):
        """Añade una constante a la tabla de constantes si no existe."""
        if lexeme not in self.constants:
            const_type = SQL_CONSTANTS["d"] if constant_type == "NUMBER" else SQL_CONSTANTS["a"]
            self.constants[lexeme] = (const_type, self.constant_count)
            self.constant_count += 1
        return ("CONSTANT", self.constants[lexeme][1])

    def get_results(self):
        """Devuelve las tablas como cadenas de texto para mostrar en la interfaz."""
        lex_table = "📌 Tabla Léxica\n"
        lex_table += f"{'Línea':<6}{'TOKEN':<15}{'TIPO':<20}{'CÓDIGO'}\n"
        for token in self.tokens:
            lex_table += f"{token[0]:<6}{token[1]:<15}{token[2]:<20}{token[3]}\n"

        id_table = "📌 Tabla de Identificadores\n"
        id_table += f"{'IDENTIFICADOR':<15}{'CÓDIGO':<10}{'LÍNEAS'}\n"
        for identifier, (code, line) in self.identifiers.items():
            id_table += f"{identifier:<15}{code:<10}{line}\n"

        const_table = "📌 Tabla de Constantes\n"
        const_table += f"{'CONSTANTE':<15}{'TIPO':<10}{'CÓDIGO'}\n"
        for const, (const_type, code) in self.constants.items():
            const_table += f"{const:<15}{const_type:<10}{code}\n"

        return lex_table, id_table, const_table
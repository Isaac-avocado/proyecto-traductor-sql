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
        self.tokens = {}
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
                            if lexeme in self.tokens:
                                self.tokens[lexeme][2].add(self.current_line)  # Agrega la línea
                            else:
                                self.tokens[lexeme] = [token_info[0], token_info[1], set()]  # Nueva entrada con conjunto vacío

                            self.tokens[lexeme][2].add(self.current_line) 
                    position = match.end()
                    break
            
            if not match:
                print(f"⚠️ Error léxico en línea {self.current_line}, posición {position}: {self.input_text[position]}")
                position += 1  # Evita bucles infinitos
                continue  

            if self.input_text[position - 1] == '\n':
                self.current_line += 1

        return None  # No hay errores

    def classify_token(self, lexeme, default_type):
        """Clasifica el token en palabras reservadas, operadores, delimitadores, identificadores o constantes."""
        
        print(f"Clasificando: {lexeme} -> {default_type}")  # Debug

        # Verificar si el identificador es una palabra reservada
        if lexeme.upper() in SQL_KEYWORDS:
            return ("KEYWORD", SQL_KEYWORDS[lexeme.upper()])
    
        # Verificar si es un operador o delimitador
        elif lexeme in SQL_RELATIONAL_OPERATORS:
            return ("RELATIONAL_OPERATOR", lexeme)
        elif lexeme in SQL_DELIMITERS:
            return ("DELIMITER", lexeme)
    
        # Identificadores válidos
        elif re.match(r"^[A-Za-z_][A-Za-z0-9_#@.]*$", lexeme):
            return self.add_identifier(lexeme)
    
        # Constantes (números y cadenas)
        elif re.match(r"^\d+$", lexeme):
            return self.add_constant(lexeme, "NUMBER")
        elif re.match(r"^'.*'$", lexeme):
            return self.add_constant(lexeme, "STRING")
    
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
        lex_table += f"{'Línea(s)':<10}{'TOKEN':<15}{'TIPO':<20}{'CÓDIGO'}\n"
        for lexeme, (token_type, code, lines) in self.tokens.items():
            lines_str = ",".join(map(str, sorted(lines)))  # Une las líneas con comas
            lex_table += f"{lines_str:<10}{lexeme:<15}{token_type:<20}{code}\n"

        id_table = "📌 Tabla de Identificadores\n"
        id_table += f"{'IDENTIFICADOR':<15}{'CÓDIGO':<10}{'LÍNEAS'}\n"
        for identifier, (code, line) in self.identifiers.items():
            id_table += f"{identifier:<15}{code:<10}{line}\n"

        const_table = "📌 Tabla de Constantes\n"
        const_table += f"{'CONSTANTE':<15}{'TIPO':<10}{'CÓDIGO'}\n"
        for const, (const_type, code) in self.constants.items():
            const_table += f"{const:<15}{const_type:<10}{code}\n"

        return lex_table, id_table, const_table

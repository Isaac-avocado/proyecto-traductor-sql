# parser_controller.py

from app.logic.parser import Parser
from app.logic.syntactic_table import SINTAX_TABLE
from app.logic.grammar_table import GRAMMAR  # Importar la gramática

class ParserController:
    def __init__(self, tokens):
        self.tokens = tokens
        self.parser = None  # Inicializar el parser como None

    def analyze(self):
        """Analiza los tokens y devuelve los resultados."""
        # Crear una nueva instancia del parser para reiniciar los datos
        self.parser = Parser(self.tokens, SINTAX_TABLE, GRAMMAR)
        result = self.parser.parse()

        if result:
            return {
                "parser_success": "✅ Análisis sintáctico completado correctamente."
            }
        else:
            return {
                "parser_errors": self.parser.get_errors()
            }

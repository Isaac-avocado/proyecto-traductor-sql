from app.logic.lexer import Lexer  # Importación absoluta

class LexerController:
    def __init__(self):
        self.lexer = None

    def analyze_text(self, input_text):
        """Analiza el texto ingresado y devuelve los resultados."""
        # Crear una nueva instancia del lexer para reiniciar los datos
        self.lexer = Lexer(input_text)
        error = self.lexer.tokenize()
        if error:
            return {"error": error}
        return {
            "tokens": self.lexer.tokens,
            "identifiers": self.lexer.identifiers,
            "constants": self.lexer.constants,
        }
# parser_controller.py

from app.logic.parser import Parser

class ParserController:
    def __init__(self):
        self.parser = Parser()

    def analyze(self, query):
        """Analiza la consulta SQL y devuelve los resultados."""
        result = self.parser.parse(query)
        if result["success"]:
            return {"parser_success": "✅ Análisis sintáctico completado correctamente."}
        else:
            # Devuelve el mensaje de error detallado proporcionado por Lark
            return {"parser_errors": [f"❌ Error de análisis sintáctico: {result['error']}"]}

from lark import Lark, UnexpectedInput

class Parser:
    def __init__(self):
        # Definir la gramática SQL en formato EBNF
        self.grammar = """
            start: "SELECT" fields "FROM" tables ("WHERE" conditions)? ";"
            fields: "*" | field ("," field)*
            field: CNAME
            tables: CNAME ("," CNAME)*
            conditions: condition ("AND" condition | "OR" condition)*
            condition: field operator value
            operator: "=" | ">" | "<" | ">=" | "<="
            value: ESCAPED_STRING | NUMBER | CNAME

            %import common.CNAME
            %import common.ESCAPED_STRING
            %import common.NUMBER
            %import common.WS
            %ignore WS
        """
        # Crear el parser de Lark
        self.parser = Lark(self.grammar, start='start', parser='lalr')

    def parse(self, query):
        """Realiza el análisis sintáctico de una consulta SQL."""
        try:
            tree = self.parser.parse(query)
            return {"success": True, "tree": tree}
        except UnexpectedInput as e:
            return {"success": False, "error": str(e)}

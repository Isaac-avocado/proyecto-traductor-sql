from lark import Lark, UnexpectedInput


class Parser:
    def __init__(self):
        # Definir la gramática SQL en formato EBNF
        self.grammar = """
            start: "SELECT" fields "FROM" tables ("WHERE" conditions)? ";"?

            fields: "*" | field ("," field)*
            field: IDENTIFIER

            tables: table_alias ("," table_alias)*
            table_alias: IDENTIFIER (IDENTIFIER)?

            conditions: condition (("AND" | "OR") condition)*

            // Condición puede ser con operadores comunes o con IN y subconsulta
            condition: field operator value
                     | field "IN" "(" subquery ")"

            operator: "=" | ">" | "<" | ">=" | "<="

            value: STRING | NUMBER | IDENTIFIER

            subquery: "SELECT" fields "FROM" tables ("WHERE" conditions)?   // Subconsulta sin punto y coma

            IDENTIFIER: /[A-Za-z_][A-Za-z0-9_#@]*(\\.[A-Za-z_][A-Za-z0-9_#@]*)*/
            STRING: /'[^']*'/  // Define cadenas entre comillas simples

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

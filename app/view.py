import ttkbootstrap as ttk
from ttkbootstrap.constants import *
from app.controllers.lexer_controller import LexerController  # Importación absoluta

class LexerApp:
    def __init__(self, root):
        self.root = root
        self.controller = LexerController()
        self.root.title("SQL Lexer")
        self.root.geometry("1024x720")
        self.root.resizable(True, True)

        self.style = ttk.Style("flatly")

        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(2, weight=1)

        # Título
        self.label = ttk.Label(
            root, text="Ingrese una consulta SQL:", font=("Arial", 12, "bold"))
        self.label.pack(pady=10)

        # Cuadro de entrada
        self.text_input = ttk.Text(
            root, height=5, font=("Consolas", 11), wrap="word")
        self.text_input.pack(fill="x", padx=10, pady=5)

        # Frame para alinear botones lado a lado
        self.button_frame = ttk.Frame(root)
        self.button_frame.pack(pady=10)

        # Botón de análisis
        self.analyze_button = ttk.Button(
            self.button_frame, text="🔍 Analizar", bootstyle=PRIMARY, command=self.analyze_text)
        self.analyze_button.pack(side="left", padx=5)

        # Botón de borrar
        self.clear_button = ttk.Button(
            self.button_frame, text="🗑️ Borrar", bootstyle=DANGER, command=self.clear_content)
        self.clear_button.pack(side="left", padx=5)

        # Sección de resultados con pestañas
        self.notebook = ttk.Notebook(root)
        self.notebook.pack(fill="both", expand=True, padx=10, pady=5)

        # Crear pestañas
        self.lexical_tab = ttk.Frame(self.notebook)
        self.identifier_tab = ttk.Frame(self.notebook)
        self.constant_tab = ttk.Frame(self.notebook)
        self.error_tab = ttk.Frame(self.notebook)

        self.notebook.add(self.lexical_tab, text="📌 Tabla Léxica")
        self.notebook.add(self.identifier_tab, text="📌 Identificadores")
        self.notebook.add(self.constant_tab, text="📌 Constantes")
        self.notebook.add(self.error_tab, text="⚠️ Errores")

        # Agregar scrollbars y áreas de texto en cada pestaña
        self.lexical_output = self.create_scrollable_text(self.lexical_tab)
        self.identifier_output = self.create_scrollable_text(self.identifier_tab)
        self.constant_output = self.create_scrollable_text(self.constant_tab)
        self.error_output = self.create_scrollable_text(self.error_tab)

    def create_scrollable_text(self, parent):
        frame = ttk.Frame(parent)
        frame.pack(fill="both", expand=True, padx=5, pady=5)

        text_area = ttk.Text(frame, wrap="word", font=("Consolas", 10))
        text_area.pack(side="left", fill="both", expand=True)

        scrollbar = ttk.Scrollbar(frame, command=text_area.yview)
        scrollbar.pack(side="right", fill="y")
        text_area.config(yscrollcommand=scrollbar.set)

        return text_area

    def analyze_text(self):
        sql_code = self.text_input.get("1.0", "end").strip()
        result = self.controller.analyze_text(sql_code)

        # Limpiar las áreas de salida antes de insertar nuevos resultados
        self.lexical_output.delete("1.0", "end")
        self.identifier_output.delete("1.0", "end")
        self.constant_output.delete("1.0", "end")
        self.error_output.delete("1.0", "end")

        if "error" in result:
            self.error_output.insert("1.0", result["error"])
        else:
            tokens = result.get("tokens", [])
            identifiers = result.get("identifiers", {})
            constants = result.get("constants", {})

            lex_table = "📌 Tabla Léxica\n"
            lex_table += f"{'Línea':<6}{'TOKEN':<15}{'TIPO':<20}{'CÓDIGO'}\n"
            for token in tokens:
                lex_table += f"{token[0]:<6}{token[1]:<15}{token[2]:<20}{token[3]}\n"

            id_table = "📌 Tabla de Identificadores\n"
            id_table += f"{'IDENTIFICADOR':<15}{'CÓDIGO':<10}{'LÍNEAS'}\n"
            for identifier, (code, line) in identifiers.items():
                id_table += f"{identifier:<15}{code:<10}{line}\n"

            const_table = "📌 Tabla de Constantes\n"
            const_table += f"{'CONSTANTE':<15}{'TIPO':<10}{'CÓDIGO'}\n"
            for const, (const_type, code) in constants.items():
                const_table += f"{const:<15}{const_type:<10}{code}\n"

            self.lexical_output.insert("1.0", lex_table)
            self.identifier_output.insert("1.0", id_table)
            self.constant_output.insert("1.0", const_table)

    def clear_content(self):
        """Borra el contenido del input y las tablas."""
        self.text_input.delete("1.0", "end")
        self.lexical_output.delete("1.0", "end")
        self.identifier_output.delete("1.0", "end")
        self.constant_output.delete("1.0", "end")
        self.error_output.delete("1.0", "end")


if __name__ == "__main__":
    root = ttk.Window(themename="flatly")
    app = LexerApp(root)
    root.mainloop()
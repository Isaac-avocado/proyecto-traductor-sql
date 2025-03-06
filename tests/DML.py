import re
import tkinter as tk
from tkinter import ttk


def apply_regex(text):
    """Aplica expresiones regulares al texto de entrada y clasifica los tokens."""
    identif_value = 401
    const_value = 601
    lines_text = text.upper().split('\n')
    const_results = []
    identif_results = []
    results = []
    errors = []

    for line_number, line in enumerate(lines_text, start=1):
        regex = re.compile(r"[A-Z0-9_]+|'[^']*'|[^A-Z0-9_\s]")
        tokens_found = regex.findall(line)

        for token in tokens_found:
            token_type = get_str_type(token)
            row_to_add = None
            value = token_type['codigo']

            if token_type['tipo'] == 4:  # Identificador
                pos = next((i for i, item in enumerate(
                    identif_results) if item['token'] == token), -1)

                if pos != -1:
                    identif_results[pos]['row'].append(line_number)
                    value = identif_results[pos]['valor']
                else:
                    value = identif_value
                    row_to_add = {'row': [line_number], 'token': token,
                                  'valor': identif_value, 'codigo': token_type['codigo']}
                    identif_results.append(row_to_add)
                    identif_value += 1

            elif token_type['tipo'] == 6:  # Constante
                value = const_value
                row_to_add = {'row': line_number, 'token': token,
                              'valor': const_value, 'codigo': token_type['codigo']}
                const_results.append(row_to_add)
                const_value += 1

            if token_type['tipo'] > 0:
                row_to_add = {'row': line_number, 'token': token,
                              'tipo': token_type['tipo'], 'codigo': value}
                results.append(row_to_add)
            else:
                row_to_add = {'row': line_number, 'token': token}
                errors.append(row_to_add)

    return results, errors, identif_results, const_results


def get_str_type(token):
    """Determina el tipo de un token dado."""
    static_elements = [
        {'str': 'SELECT', 'codigo': 10, 'tipo': 1},
        {'str': 'FROM', 'codigo': 11, 'tipo': 1},
        {'str': 'WHERE', 'codigo': 12, 'tipo': 1},
        {'str': 'IN', 'codigo': 13, 'tipo': 1},
        {'str': 'AND', 'codigo': 14, 'tipo': 1},
        {'str': 'OR', 'codigo': 15, 'tipo': 1},
        {'str': 'CREATE', 'codigo': 16, 'tipo': 1},
        {'str': 'TABLE', 'codigo': 17, 'tipo': 1},
        {'str': ',', 'codigo': 50, 'tipo': 5},
        {'str': '.', 'codigo': 51, 'tipo': 5},
        {'str': '>', 'codigo': 81, 'tipo': 8},
        {'str': '<', 'codigo': 82, 'tipo': 8},
        {'str': '=', 'codigo': 83, 'tipo': 8},
    ]

    for element in static_elements:
        if element['str'] == token:
            return element

    obj = {'str': token, 'codigo': 0, 'tipo': 0}

    if re.match(r"^-?[0-9]+(\.[0-9]+)?$", token):
        obj['codigo'] = 61
        obj['tipo'] = 6
    elif re.match(r"^'[a-zA-Z0-9_]+'$", token):
        obj['codigo'] = 62
        obj['tipo'] = 6
    elif re.match(r"^[a-zA-Z0-9_]+$", token):
        obj['codigo'] = 400
        obj['tipo'] = 4

    return obj


def show_results():
    """Muestra los resultados del análisis en las tablas correspondientes."""
    text = text_input.get("1.0", tk.END).strip()
    results, errors, identif_results, const_results = apply_regex(text)

    # Limpiar las tablas antes de mostrar nuevos resultados
    for table in [results_table, errors_table, identif_table, const_table]:
        for row in table.get_children():
            table.delete(row)

    # Insertar resultados en la tabla de resultados
    for result in results:
        results_table.insert("", tk.END, values=(
            result['row'], result['token'], result['tipo'], result['codigo']))

    # Insertar errores en la tabla de errores
    for error in errors:
        errors_table.insert("", tk.END, values=(error['row'], error['token']))

    # Insertar identificadores en la tabla de identificadores
    for ident in identif_results:
        identif_table.insert("", tk.END, values=(", ".join(
            map(str, ident['row'])), ident['token'], ident['valor'], ident['codigo']))

    # Insertar constantes en la tabla de constantes
    for const in const_results:
        const_table.insert("", tk.END, values=(
            const['row'], const['token'], const['valor'], const['codigo']))


# Configuración de la interfaz gráfica
root = tk.Tk()
root.title("Analizador Léxico")
root.state("zoomed")

frame_top = tk.Frame(root)
frame_top.pack(fill="x", padx=10, pady=10)

text_input = tk.Text(frame_top, height=5)
text_input.pack(side="left", expand=True, fill="both", padx=5)

tk.Button(frame_top, text="Analizar", command=show_results).pack(
    side="right", padx=5)

frame_tables = tk.Frame(root)
frame_tables.pack(expand=True, fill="both", padx=10, pady=10)

# Definición de las tablas
results_table = ttk.Treeview(frame_tables, columns=(
    "row", "token", "tipo", "codigo"), show='headings')
errors_table = ttk.Treeview(
    frame_tables, columns=("row", "token"), show='headings')
identif_table = ttk.Treeview(frame_tables, columns=(
    "row", "token", "valor", "codigo"), show='headings')
const_table = ttk.Treeview(frame_tables, columns=(
    "row", "token", "valor", "codigo"), show='headings')

# Configuración de encabezados de las tablas
results_table.heading("row", text="Fila")
results_table.heading("token", text="Token")
results_table.heading("tipo", text="Tipo")
results_table.heading("codigo", text="Código")

errors_table.heading("row", text="Fila")
errors_table.heading("token", text="Token")

identif_table.heading("row", text="Filas")
identif_table.heading("token", text="Token")
identif_table.heading("valor", text="Valor")
identif_table.heading("codigo", text="Código")

const_table.heading("row", text="Fila")
const_table.heading("token", text="Token")
const_table.heading("valor", text="Valor")
const_table.heading("codigo", text="Código")

# Ajustar el tamaño de las columnas
results_table.column("row", width=50, anchor="center")
results_table.column("token", width=150, anchor="w")
results_table.column("tipo", width=50, anchor="center")
results_table.column("codigo", width=50, anchor="center")

errors_table.column("row", width=50, anchor="center")
# Ajustar el tamaño de las columnas para la tabla de errores
errors_table.column("token", width=150, anchor="w")

# Ajustar el tamaño de las columnas para la tabla de identificadores
identif_table.column("row", width=50, anchor="center")
identif_table.column("token", width=150, anchor="w")
identif_table.column("valor", width=100, anchor="center")
identif_table.column("codigo", width=50, anchor="center")

# Ajustar el tamaño de las columnas para la tabla de constantes
const_table.column("row", width=50, anchor="center")
const_table.column("token", width=150, anchor="w")
const_table.column("valor", width=100, anchor="center")
const_table.column("codigo", width=50, anchor="center")

# Empaquetar las tablas
results_table.pack(side="left", expand=True, fill="both", padx=5)
errors_table.pack(side="left", expand=True, fill="both", padx=5)
identif_table.pack(side="left", expand=True, fill="both", padx=5)
const_table.pack(side="left", expand=True, fill="both", padx=5)

# Iniciar el bucle principal de la interfaz gráfica
root.mainloop()

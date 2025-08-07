import re
import sys
import argparse
import os
import matplotlib.pyplot as plt

class Node:
    def __init__(self, symbol, left=None, right=None):
        self.symbol = symbol
        self.left = left
        self.right = right

    def __repr__(self):
        return f"Node({self.symbol})"

def simplify_regex(regex):
    """
    Expande las extensiones + y ? usando equivalencias:
      R+ -> (R)(R*)
      R? -> (R|ε)
    """
    operand = r'(\([^()]+\)|[a-zA-Z0-9ε])'
    pattern_plus = re.compile(operand + r'\+')
    pattern_q    = re.compile(operand + r'\?')
    prev = None
    while prev != regex:
        prev = regex
        regex = pattern_plus.sub(lambda m: f"({m.group(1)}{m.group(1)}*)", regex)
        regex = pattern_q.sub(lambda m: f"({m.group(1)}|ε)", regex)
    return regex

def insert_concat(regex):
    """
    Inserta explícitamente el operador de concatenación '.' donde aplica.
    """
    result = []
    tokens = list(regex)
    operands = set("abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789ε")
    for i, c in enumerate(tokens):
        result.append(c)
        if c in operands or c in [')', '*']:
            if i + 1 < len(tokens) and (tokens[i+1] in operands or tokens[i+1] == '('):
                result.append('.')
    return ''.join(result)

def regex_to_postfix(regex):
    """
    Convierte infix (con '.') a postfix usando Shunting Yard.
    """
    precedence = {'*': 3, '.': 2, '|': 1}
    output = []
    stack = []
    for token in regex:
        if token.isalnum() or token == 'ε':
            output.append(token)
        elif token == '(':
            stack.append(token)
        elif token == ')':
            while stack and stack[-1] != '(':
                output.append(stack.pop())
            stack.pop()  # eliminar '('
        else:
            # operador (*, ., |)
            while stack and stack[-1] != '(' and precedence.get(stack[-1], 0) >= precedence.get(token, 0):
                output.append(stack.pop())
            stack.append(token)
    while stack:
        output.append(stack.pop())
    return ''.join(output)

def postfix_to_syntax_tree(postfix):
    """
    Construye el árbol sintáctico a partir de la expresión en postfix.
    """
    stack = []
    for token in postfix:
        if token.isalnum() or token == 'ε':
            stack.append(Node(token))
        elif token == '*':
            child = stack.pop()
            stack.append(Node('*', left=child))
        elif token in ['.', '|']:
            right = stack.pop()
            left  = stack.pop()
            stack.append(Node(token, left, right))
        else:
            raise ValueError(f"Token desconocido: {token}")
    return stack[0]

def assign_positions(node, y=0, level_gap=1.5, sibling_gap=2, positions=None, next_x=None):
    """
    Asigna coordenadas (x,y) a cada nodo usando un recorrido infijo.
    """
    if positions is None:
        positions = {}
    if next_x is None:
        next_x = {'val': 0}

    if node.left:
        assign_positions(node.left, y - level_gap, level_gap, sibling_gap, positions, next_x)

    xpos = next_x['val'] * sibling_gap
    positions[node] = (xpos, y)
    next_x['val'] += 1

    if node.right:
        assign_positions(node.right, y - level_gap, level_gap, sibling_gap, positions, next_x)

    return positions

def draw_syntax_tree_matplotlib(root, output_filename='tree.png'):
    """
    Dibuja el árbol sintáctico usando matplotlib y guarda como PNG.
    """
    print(f"[DEBUG] DIBUJANDO árbol en {output_filename}")
    positions = assign_positions(root)
    fig, ax = plt.subplots(figsize=(8, 6))

    for node, (x, y) in positions.items():
        # Nodo
        circle = plt.Circle((x, y), radius=0.4, edgecolor='black', facecolor='white', zorder=2)
        ax.add_patch(circle)
        ax.text(x, y, node.symbol, ha='center', va='center', zorder=3)
        # Aristas
        if node.left:
            x2, y2 = positions[node.left]
            ax.plot([x, x2], [y, y2], 'k-', zorder=1)
        if node.right:
            x2, y2 = positions[node.right]
            ax.plot([x, x2], [y, y2], 'k-', zorder=1)

    ax.set_aspect('equal')
    ax.axis('off')
    fig.tight_layout()
    fig.savefig(output_filename, dpi=150)
    plt.close(fig)
    print(f"Árbol guardado como {output_filename}")

def process_regex(regex, index):
    print(f"\n=== Procesando expresión #{index+1} ===")
    print(f"Original:    {regex}")
    simplified = simplify_regex(regex)
    print(f"Simplificado:{simplified}")
    with_concat = insert_concat(simplified)
    print(f"Con '.':     {with_concat}")
    postfix = regex_to_postfix(with_concat)
    print(f"Postfix:     {postfix}")
    tree = postfix_to_syntax_tree(postfix)
    # Llamamos a la versión con matplotlib
    draw_syntax_tree_matplotlib(tree, output_filename=f"tree_{index+1}.png")

def main():
    parser = argparse.ArgumentParser(description='Convertir regex a árbol sintáctico')
    parser.add_argument('file', help='Archivo de texto con una expresión regular por línea')
    args = parser.parse_args()

    try:
        with open(args.file, encoding='utf-8') as f:
            for i, line in enumerate(f):
                regex = line.strip()
                if regex:
                    process_regex(regex, i)
    except FileNotFoundError:
        print(f"Archivo no encontrado: {args.file}", file=sys.stderr)
        sys.exit(1)

    # Listado final de archivos para verificar
    print("\n[INFO] Directorio de trabajo:", os.getcwd())
    print("[INFO] Contenido:", os.listdir())

if __name__ == '__main__':
    main()

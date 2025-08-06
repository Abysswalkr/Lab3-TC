import re
import sys
import argparse
from graphviz import Digraph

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
        # Expand +
        regex = pattern_plus.sub(lambda m: f"({m.group(1)}{m.group(1)}*)", regex)
        # Expand ?
        regex = pattern_q.sub(lambda m: f"({m.group(1)}|ε)", regex)
    return regex


def insert_concat(regex):
    """
    Inserta explicitamente el operador de concatenación '.' donde aplica.
    """
    result = []
    tokens = list(regex)
    operands = set(list('abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789ε'))
    for i, c in enumerate(tokens):
        result.append(c)
        # Si c es operando, ')' o '*', y el siguiente es operando o '(', insertamos concatenación
        if c in operands or c in [')', '*']:
            if i + 1 < len(tokens) and (tokens[i+1] in operands or tokens[i+1] == '('):
                result.append('.')
    return ''.join(result)


def regex_to_postfix(regex):
    """
    Convierte una expresión infix (con '.' para concatenación) a postfix.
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
            # operador: *, ., |
            while stack and stack[-1] != '(' and precedence.get(stack[-1], 0) >= precedence.get(token, 0):
                output.append(stack.pop())
            stack.append(token)
    # vaciar la pila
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


def draw_syntax_tree(root, output_filename='tree'):
    """
    Dibuja el árbol sintáctico usando graphviz y guarda como PNG.
    """
    dot = Digraph(comment='Árbol Sintáctico')
    def add_nodes_edges(node):
        uid = str(id(node))
        dot.node(uid, label=node.symbol)
        if node.left:
            dot.edge(uid, str(id(node.left)))
            add_nodes_edges(node.left)
        if node.right:
            dot.edge(uid, str(id(node.right)))
            add_nodes_edges(node.right)
    add_nodes_edges(root)
    dot.render(filename=output_filename, format='png', cleanup=True)
    print(f"Árbol guardado como {output_filename}.png")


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
    draw_syntax_tree(tree, output_filename=f'tree_{index+1}')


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

if __name__ == '__main__':
    main()

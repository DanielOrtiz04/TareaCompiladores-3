import re

codigo = "while (radio <= 10.5) { area = 3.14 * radio ^ 2; }"

TOKENS = [
    ('RESERVADA',  r'\b(while|if|for|else)\b'),
    ('NUM_REAL',   r'\d+\.\d+'),
    ('NUM_ENTERO', r'\d+'),
    ('OP',         r'<=|>=|==|!=|[=<>+\-*/^]'),
    ('PUNTUACION', r'[(){};]'),
    ('ID',         r'[a-zA-Z_]\w*'),
]

patron = '|'.join(f'(?P<{n}>{p})' for n, p in TOKENS)
tabla_simbolos = {}

print(f"{'#':<4} {'LEXEMA':<10} {'TOKEN':<12} {'ATRIBUTO'}")
print("-" * 45)

for i, m in enumerate(re.finditer(patron, codigo), 1):
    tipo, lexema = m.lastgroup, m.group()
    atributo = '—'
    if tipo == 'ID':
        tabla_simbolos.setdefault(lexema, len(tabla_simbolos)+1)
        atributo = f'Sim[{tabla_simbolos[lexema]}]'
    elif tipo in ('NUM_REAL', 'NUM_ENTERO'):
        atributo = f'Val: {lexema}'
    print(f"{i:<4} {lexema:<10} {tipo:<12} {atributo}")

print("\nTabla de Símbolos:", tabla_simbolos)
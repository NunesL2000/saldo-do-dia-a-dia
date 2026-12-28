import argparse
import json
import sqlite3
from decimal import Decimal, InvalidOperation

MAXIMO_POR_LANCAMENTO = Decimal('9999999999999999.99')

def money(value):
    try:
        n = Decimal(str(value).replace(',', '.'))
    except InvalidOperation:
        raise ValueError('valor monetário inválido')
    if not n.is_finite() or n < 0 or n.as_tuple().exponent < -2:
        raise ValueError('valor deve ser não negativo e ter até duas casas decimais')
    if n > MAXIMO_POR_LANCAMENTO:
        raise ValueError(f'valor excede o limite por lançamento de {MAXIMO_POR_LANCAMENTO}')
    numerador, denominador = n.as_integer_ratio()
    return numerador * 100 // denominador

def text(value):
    value = value.strip()
    if not value:
        raise ValueError('texto obrigatório')
    return value

def connect(path):
    db = sqlite3.connect(path)
    db.execute('CREATE TABLE IF NOT EXISTS registros (id INTEGER PRIMARY KEY, dados TEXT NOT NULL)')
    return db

def add(db, data):
    cursor = db.execute('INSERT INTO registros(dados) VALUES (?)', (json.dumps(data, ensure_ascii=False),))
    db.commit()
    return cursor.lastrowid

def all_rows(db):
    return [(i, json.loads(data)) for i, data in db.execute('SELECT id, dados FROM registros ORDER BY id')]

def main():
    parser = argparse.ArgumentParser(description=DESCRICAO)
    parser.add_argument('--db', default='dados.sqlite3', help='caminho do banco SQLite local')
    parser.add_argument('acao', choices=ACOES)
    parser.add_argument('argumentos', nargs='*')
    args = parser.parse_args()
    try:
        with connect(args.db) as db:
            resultado = executar(db, args.acao, args.argumentos)
        print(json.dumps(resultado, ensure_ascii=False, indent=2))
    except (ValueError, TypeError, IndexError, InvalidOperation, sqlite3.Error) as exc:
        parser.exit(2, 'Erro: ' + str(exc) + '\n')
DESCRICAO = 'Registra receitas e despesas e calcula saldo.'
ACOES = ['adicionar', 'listar', 'saldo']

def executar(db, acao, a):
    if acao == 'adicionar':
        if len(a) != 3 or a[0] not in ('receita', 'despesa'):
            raise ValueError('use receita|despesa descrição valor')
        return add(db, {'tipo': a[0], 'descricao': text(a[1]), 'centavos': money(a[2])})
    if a:
        raise ValueError('ação não recebe argumentos')
    rows = all_rows(db)
    if acao == 'listar':
        return [{'id': i, **r} for i, r in rows]
    receita = sum((r['centavos'] for _, r in rows if r['tipo'] == 'receita'))
    despesa = sum((r['centavos'] for _, r in rows if r['tipo'] == 'despesa'))
    return {'receitas_centavos': receita, 'despesas_centavos': despesa, 'saldo_centavos': receita - despesa}
if __name__ == '__main__':
    main()

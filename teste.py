import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

class Teste(unittest.TestCase):

    def test_fluxo(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        db = str(Path(tmp.name) / 'dados.sqlite3')

        def call(*args):
            return subprocess.run([sys.executable, '-X', 'utf8', 'app.py', '--db', db, *args], capture_output=True, text=True, encoding='utf-8')

        def run(*args):
            result = call(*args)
            self.assertEqual(result.returncode, 0, result.stderr)
            return json.loads(result.stdout)

        def fails(*args):
            self.assertNotEqual(call(*args).returncode, 0)
        self.assertEqual(run('saldo')['saldo_centavos'], 0)
        run('adicionar', 'receita', 'Salario', '100.00')
        run('adicionar', 'despesa', 'Conta', '120.50')
        self.assertEqual(run('saldo')['saldo_centavos'], -2050)
        fails('adicionar', 'despesa', 'Conta', '-1')
        run('adicionar', 'receita', 'Limite fictício', '9999999999999999.99')
        self.assertEqual(run('saldo')['saldo_centavos'], 999999999999997949)
        fails('adicionar', 'receita', 'Fora da faixa', '10000000000000000.00')
        self.assertEqual(run('saldo')['saldo_centavos'], 999999999999997949)
if __name__ == '__main__':
    unittest.main()

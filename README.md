# Saldo do Dia a Dia

Versão inicial em desenvolvimento.

Registra receitas e despesas e calcula saldo.

## Requisitos e uso

Python 3.13, somente biblioteca padrão. No terminal, execute na pasta do projeto:

```powershell
python app.py --db amostra.sqlite3 adicionar receita Salario 1000.00
python app.py --db amostra.sqlite3 adicionar despesa Mercado 120.50
python app.py --db amostra.sqlite3 saldo
```

Use `python app.py --help` para ver ações. Argumentos com espaços devem ficar entre aspas. Valores monetários usam ponto ou vírgula e até duas casas decimais; a saída representa valores em centavos. O banco `dados.sqlite3` é criado na pasta atual; `--db caminho` escolhe outro arquivo.

## Testes

```powershell
python teste.py
```

Os testes usam dados fictícios em uma pasta temporária.

## Limites

Sem categorias, importação bancária ou conciliação automática. Aplicação local para uso individual; faça cópias do banco.

Comece os exemplos em uma pasta sem banco de dados ou use um arquivo novo com `--db`. Os identificadores ilustrados pressupõem um banco vazio.

## Evidência de teste

A suíte e o roteiro com Python 3.13.3 e SQLite no Windows verificaram vírgula e ponto, valores inteiros em centavos, saldo após reabrir, teto, recusas sem gravar e isolamento entre bancos.

## Pendências e privacidade

Cada lançamento é limitado a 9999999999999999,99 para manter a conversão dentro da faixa escolhida. A validação exige valor não negativo e até duas casas decimais. O banco SQLite fica local e legível. Guarde backups privados. Concorrência e outras plataformas seguem sem ensaio.

## Contribuição e licença

Inclua a sequência de comandos com valores, descrições e banco fictícios. Consulte a [licença MIT](LICENSE).

# Playbook: Mapa do Lucro

From an empty folder to a working kit.

## What you’ll build

A calculator that shows how much profit you earn per hour on each service and simulates shifting hours from one service to another.

```
service table → number check → profit per hour and share → simulated shift of hours → decision
```

## Before you start

- Python 3.8 or later. Tested on Linux on 22/12/2026.
- There’s no extra cost. If you use Claude Code or Codex, you can use the subscription you already have.

## The final file layout

| File | What it’s for |
|---|---|
| `README.en.md` | overview and commands |
| `PLAYBOOK.en.md` | this manual |
| `mapa.py` | the program |
| `exemplos/servicos.csv` | 4 services with made-up numbers |
| `tests/test_mapa.py` | 11 tests |

## Step 1: Create the folder

Who does it — 🧠 you

```bash
mkdir -p mapa-do-lucro/tests mapa-do-lucro/exemplos
cd mapa-do-lucro
git init
```

Run `ls` to check that the folders you created appear.

## Step 2: Create the example file

Who does it — 🧠 you

Put this in `exemplos/servicos.csv`.

```csv
servico,receita,horas,custos
Projeto sob medida,60000,400,36000
Workshop para equipe,24000,60,3000
Consultoria avulsa,9000,30,0
Manutenção mensal,12000,150,1500
```

Run `ls exemplos` to check that servicos.csv appears.

## Step 3: Create the program

Who does it — 🤖 Claude Code or Codex

Paste this prompt.

```
Create mapa.py using only Python’s standard library. It reads a CSV with the columns servico, receita, horas, and custos. Reject an unexpected header, a duplicate service, zero hours, an invalid number, or a row with too many or too few columns. A comma used as a decimal separator can cause the wrong column count. Also reject numbers that use a period as the thousands separator, such as 60.000, because Python would read it as 60. Show a clear error message for each case. Show profit, profit per hour, share of revenue, and share of hours. Sort the results by profit per hour. Use --mover, --de, and --para to simulate shifting hours from one service to another, adjusting revenue and costs in proportion to the hours. Make it clear that the result is an estimate.
```

You’ll find the finished version in [`mapa.py`](mapa.py). Compare it with yours.

Run `python3 mapa.py --help` to check that the program displays its help text.

## Step 4: Create the tests

Who does it — 🤖 Claude Code or Codex

Copy [`tests/test_mapa.py`](tests/test_mapa.py) from the repository into the `tests` folder. It contains 11 tests. If your program uses different function names, ask the AI to update the program to match the tests.

Run `python3 -m unittest discover -s tests` and check that it ends with `OK`.

## Step 5: Run the program

Who does it — ⚙️ the program

Run `python3 mapa.py exemplos/servicos.csv` and check that Workshop para equipe (Team workshop) shows 350 per hour and Projeto sob medida (Custom project) shows 60 per hour.

## Scheduling

Run the program whenever you need to make a decision.

## Troubleshooting

- **`use número simples` (use a plain number).** Remove the R$, the thousands separator, and the decimal comma. `12.000,00` becomes `12000`.
- **`a primeira linha tem de ser` (the first line must be).** Your spreadsheet used semicolons as separators when it exported the file. Save it as a comma-separated CSV.

## Next steps

- Add a column for time spent on sales so you can see how much it costs to win each customer.
- Run the calculation by customer instead of by service.

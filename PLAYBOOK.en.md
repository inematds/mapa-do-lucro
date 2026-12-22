# Playbook: Mapa do Lucro

From an empty folder to a working kit.

## What you’ll build

A calculator that shows how much profit you make per hour on each service and simulates shifting hours from one service to another.

```
tabela de serviços → conferência dos números → lucro por hora e peso → simulação da troca → decisão
```

## Before you start

- Python 3.8 or newer. Tested on Linux on 22 December 2026.
- No extra cost. If you use Claude Code or Codex, your existing subscription covers it.

## Final project structure

| File | What it’s for |
|---|---|
| `README.md` | Overview and commands |
| `PLAYBOOK.md` | This guide |
| `mapa.py` | The program |
| `exemplos/servicos.csv` | 4 services with made-up numbers |
| `tests/test_mapa.py` | 7 tests |

## Step 1: Create the folder

Who does it — 🧠 you

```bash
mkdir -p mapa-do-lucro/tests mapa-do-lucro/exemplos
cd mapa-do-lucro
git init
```

Run `ls` to check that the new folders appear.

## Step 2: Create the example file

Who does it — 🧠 you

Put the following in `exemplos/servicos.csv`:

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

Paste this prompt:

```
Create mapa.py using only Python’s standard library. Read a CSV with the columns servico, receita, horas, and custos. Reject an incorrect header, a duplicate service, zero hours, or an invalid number, and show a clear error message. Show profit, profit per hour, share of revenue, and share of hours. Sort the services by profit per hour. Use --mover, --de, and --para to simulate moving hours from one service to another. Scale revenue and costs in proportion to the hours, and make it clear that the result is an estimate, not a promise.
```

The finished version is in [`mapa.py`](mapa.py). Compare it with yours.

Run `python3 mapa.py --help` to check that the program shows its help text.

## Step 4: Create the tests

Who does it — 🤖 Claude Code or Codex

Copy [`tests/test_mapa.py`](tests/test_mapa.py) from the repository into the `tests` folder. It contains 7 tests. If your program uses different function names, ask the AI to update the program to match the tests.

Run `python3 -m unittest discover -s tests` and check that it ends with `OK`.

## Step 5: Run the program

Who does it — ⚙️ the program

Run `python3 mapa.py exemplos/servicos.csv` and check that Workshop para equipe (Team workshop) shows 350 per hour and Projeto sob medida (Custom project) shows 60 per hour.

## Scheduling

You can run the program whenever you need to make a decision.

## Troubleshooting

- **`use número simples` (use a plain number)** — Remove the R$, the thousands separator, and the decimal comma. Enter `12.000,00` as `12000`.
- **`a primeira linha tem de ser` (the first line must be)** — Your spreadsheet exported the file with semicolons. Save it as a comma-separated CSV.

## Next steps

- Add a column for hours spent on sales so you can see what it costs to win each client.
- Run the analysis by client instead of by service.

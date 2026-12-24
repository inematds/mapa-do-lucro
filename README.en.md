# Mapa do Lucro

[![Mapa do Lucro](guia/assets/banner-en.jpg)](https://inematds.github.io/mapa-do-lucro/guia/en/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## What it is

Mapa do Lucro is a free kit for anyone who sells services, brings in revenue, and has little left over. You record the revenue, costs, and hours for each service. The program shows your profit per hour, how much of your revenue and time each service accounts for, and what changes if you shift hours from one service to another. The program keeps your numbers on your computer. It does not do your accounting or tell you what to charge.

## 📖 User guide

Read the full guide (overview and step-by-step instructions) at **https://inematds.github.io/mapa-do-lucro/guia/en/**

To build it from scratch, see [PLAYBOOK.en.md](PLAYBOOK.en.md).

## Get started by pasting this prompt into your AI tool

Open Claude Code or Codex and paste the following.

```
Read the repository at https://github.com/inematds/mapa-do-lucro (README.en.md and mapa.py). Explain in plain language what it calculates. Do not install or change anything until I say yes. Then ask me about the services I sell, one at a time. For each service, ask for the revenue, the costs I pay to others, and the hours I spend. Use the same time period for all of them. If I do not know the hours, help me estimate them and mark them as estimates. Create the file in my folder, run the program, and explain the results. At the end, suggest two ways I could shift hours between services and tell me what would need to be true for each one to work. Do not make up any of my numbers.
```

**Don’t have Claude Code or Codex?** They may require a subscription. The [guide](https://inematds.github.io/mapa-do-lucro/guia/en/) has a form you can use to compare two services right on the page, for free and without installing anything.
**Where can you download it?** There is no installer. The repository is at https://github.com/inematds/mapa-do-lucro.

## What’s in the kit

This kit helps you find out which of your services makes the most profit per hour and test a shift in hours on paper before you sell more. Here’s what you get:

**What the program does**

- **[Profit per hour](mapa.py)**: shows the profit and profit per hour for each service, ranked from highest to lowest, plus the total.
- **[Share of revenue and hours](mapa.py)**: shows how much of your revenue each service brings in and how much of your hours it takes, as percentages.
- **[Shifting hours](mapa.py)**: simulates moving hours from one service to another and shows the difference in profit, assuming you can sell them at the same rate.
- **[Number check](mapa.py)**: rejects mistyped numbers, duplicate services, or zero hours and explains what to fix.

**What's included**

- **[Example table](exemplos/servicos.csv)**: includes 4 services with made-up numbers; you copy it and replace them with your own.
- **[Playbook](PLAYBOOK.en.md)**: teaches you how to build the kit from scratch in 5 steps, with a ready-made prompt for your AI to create the program.
- **[Automated tests](tests/test_mapa.py)**: checks in 11 tests that the math, the shift in hours, and the error messages work.

---

## Technical setup

You need **Python 3.8 or later** and its standard library. The program runs locally without internet access or AI.

```bash
git clone https://github.com/inematds/mapa-do-lucro.git
cd mapa-do-lucro
python3 -m unittest discover -s tests
```

All 11 tests should pass, and the test runner should display `OK`.

### Commands

The program replies in Portuguese; ask your AI to translate the output.

| Command | What it does |
|---|---|
| `python3 mapa.py exemplos/servicos.csv` | Shows the results for the sample data |
| `python3 mapa.py exemplos/servicos.csv --mover 40 --de "Projeto sob medida" --para "Workshop para equipe"` | Simulates shifting hours from one service to another |
| `cp exemplos/servicos.csv meus-servicos.csv` | Creates your own file so you can replace the sample names and numbers |

Exit code 0 means the calculation succeeded. Exit code 2 means there is a problem with the file or an option. The program explains the problem.

### Files

| File | What it contains |
|---|---|
| `mapa.py` | The program |
| `exemplos/servicos.csv` | 4 services with sample numbers |
| `tests/test_mapa.py` | 11 tests |

### How the calculations work

- The file has four columns named `servico,receita,horas,custos`. Use the same time period for every row.
- Enter a plain number with no thousands separator and use a period as the decimal separator, as in `12000` or `1250.50`. If a number uses a period as the thousands separator (`12.000`) or a comma as the decimal separator (`1250,50`), the program rejects the line and displays a warning.
- Costs are what you pay to others. Record your own time in the hours column.
- When you shift hours, the program assumes revenue and costs change in direct proportion to the hours.

## The process from start to finish

1. 🧠 Record your revenue, hours, and costs for the period. `cp exemplos/servicos.csv meus-servicos.csv`
2. ⚙️ Run the program to see your results. `python3 mapa.py meus-servicos.csv`
3. 🧠 Pick a shift in hours to test and run the program again with `--mover`, `--de`, and `--para`.
4. 🧠 Repeat the process the following month using the hours you recorded.

🧠 you · ⚙️ program

## License

MIT. Free and open content from [INEMA.CLUB](https://inema.club).

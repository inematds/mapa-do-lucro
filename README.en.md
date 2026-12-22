# Mapa do Lucro

[![Mapa do Lucro](guia/assets/banner-en.jpg)](https://inematds.github.io/mapa-do-lucro/guia/en/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## What it is

Mapa do Lucro is a free kit for anyone who sells services, earns revenue, and wonders where the money went. You record the revenue, costs, and hours for each service. The program shows your profit per hour, how much of your revenue and time each service accounts for, and what changes if you shift hours from one service to another. Your numbers stay on your computer. The program leaves bookkeeping and pricing decisions to you.

## 📖 User guide

[Full guide with an overview and step-by-step instructions](https://inematds.github.io/mapa-do-lucro/guia/en/)

Build it from scratch with [PLAYBOOK.en.md](PLAYBOOK.en.md).

## Get started by pasting this prompt into your AI tool

Open Claude Code or Codex and paste the following.

```
Read the repository at https://github.com/inematds/mapa-do-lucro (the README and mapa.py). Explain what it calculates in simple language. Don't install or change anything until I say yes. Then ask me about the services I sell, one at a time. For each service, ask for the revenue, the costs I paid to others, and the hours I worked, all for the same period. If I don't know the hours, help me estimate them and mark them as estimates. Create the file in my folder, run the program, and explain the results. Finally, suggest two ways to shift hours between services that I can test, and tell me what would need to be true for each one to work. Don't make up any of my numbers.
```

**Need Claude Code or Codex?** They may require a subscription. The [guide](https://inematds.github.io/mapa-do-lucro/guia/en/) has a free worksheet you can use right on the page to compare two services without installing anything.
**Where can you download it?** You can get the files directly from the repository at https://github.com/inematds/mapa-do-lucro.

---

## Technical setup

You need **Python 3.8 or later** and its standard library. The program runs locally without an internet connection or AI.

```bash
git clone https://github.com/inematds/mapa-do-lucro.git
cd mapa-do-lucro
python3 -m unittest discover -s tests
```

All 7 tests should pass, and the test runner should end with `OK`.

### Commands

The program replies in Portuguese; ask your AI to translate the output.

| Command | What it does |
|---|---|
| `python3 mapa.py exemplos/servicos.csv` | Shows the report for the sample data |
| `python3 mapa.py exemplos/servicos.csv --mover 40 --de "Projeto sob medida" --para "Workshop para equipe"` | Simulates shifting hours between services |
| `cp exemplos/servicos.csv meus-servicos.csv` | Creates your own file so you can replace the names and numbers |

Exit code 0 means the calculation succeeded. Exit code 2 means there was a problem with the file or an option. The program explains the error.

### Files

| File | What's inside |
|---|---|
| `mapa.py` | The program |
| `exemplos/servicos.csv` | 4 sample services with made-up numbers |
| `tests/test_mapa.py` | 7 tests |

### How it works

- The file has 4 columns in this order: `servico,receita,horas,custos`. Use the same period for every row.
- Enter plain numbers with a decimal point for cents, as in `12000` or `1250.50`.
- Costs are what you pay others. Record your own time in the hours column.
- The simulation assumes revenue and costs change in proportion to the hours.

## The process from start to finish

1. 🧠 Record your revenue, hours, and costs for the period. `cp exemplos/servicos.csv meus-servicos.csv`
2. ⚙️ Generate the report. `python3 mapa.py meus-servicos.csv`
3. 🧠 Choose a shift in hours to test and run the program again with `--mover`, `--de`, and `--para`.
4. 🧠 Repeat next month using the hours you recorded.

🧠 you · ⚙️ program

## License

MIT. Free and open content from [INEMA.CLUB](https://inema.club).

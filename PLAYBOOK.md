# Playbook: Mapa do Lucro

Da pasta vazia ao kit funcionando.

## O que você vai construir

Uma calculadora que mostra quanto cada hora de cada serviço rende e simula a troca de horas entre eles.

```
tabela de serviços → conferência dos números → lucro por hora e peso → simulação da troca → decisão
```

## Antes de começar

- Python 3.8 ou mais novo. Testado em Linux em 22/12/2026.
- Custo: nenhum. Se usar o Claude Code ou o Codex, conta a assinatura que você já tem.

## A árvore final

| Arquivo | Para que serve |
|---|---|
| `README.md` | apresentação e comandos |
| `PLAYBOOK.md` | este manual |
| `mapa.py` | o programa |
| `exemplos/servicos.csv` | 4 serviços com números inventados |
| `tests/test_mapa.py` | 11 testes |

## Passo 1: Criar a pasta

Quem faz: 🧠 você

```bash
mkdir -p mapa-do-lucro/tests mapa-do-lucro/exemplos
cd mapa-do-lucro
git init
```

Conferência: `ls` → aparecem as pastas criadas.

## Passo 2: Criar o arquivo de exemplo

Quem faz: 🧠 você

Conteúdo de `exemplos/servicos.csv`:

```csv
servico,receita,horas,custos
Projeto sob medida,60000,400,36000
Workshop para equipe,24000,60,3000
Consultoria avulsa,9000,30,0
Manutenção mensal,12000,150,1500
```

Conferência: `ls exemplos` → aparece servicos.csv.

## Passo 3: Criar o programa

Quem faz: 🤖 Claude Code ou Codex

Cole este pedido:

```
Crie mapa.py, em Python puro. Ele lê um CSV com servico, receita, horas e custos. Recuse cabeçalho diferente, serviço repetido, horas zeradas, número inválido e linha com coluna a mais ou a menos (é o que a vírgula nos centavos causa), com mensagem clara. Recuse também número com ponto de milhar, como 60.000, porque o Python leria 60. Mostre lucro, lucro por hora, peso na receita e peso nas horas, em ordem de lucro por hora. Com --mover, --de e --para, simule levar horas de um serviço para outro, com receita e custos na mesma proporção, e avise que é uma conta, não uma promessa.
```

A versão pronta está em [`mapa.py`](mapa.py). Compare com a sua.

Conferência: `python3 mapa.py --help` → mostra a ajuda do programa.

## Passo 4: Criar os testes

Quem faz: 🤖 Claude Code ou Codex

Copie [`tests/test_mapa.py`](tests/test_mapa.py) do repositório para a pasta `tests`. São 11 testes. Se o seu programa usa outros nomes de função, peça à IA para ajustar o programa, não os testes.

Conferência: `python3 -m unittest discover -s tests` → termina em `OK`.

## Passo 5: Rodar de verdade

Quem faz: ⚙️ programa

Conferência: `python3 mapa.py exemplos/servicos.csv` → o workshop aparece com 350 por hora e o projeto sob medida com 60.

## Agendamento

Não precisa. É um programa que você roda quando quer decidir.

## Quando der errado

- **`use número simples`:** Tire o R$, o ponto de milhar e a vírgula: `12.000,00` vira `12000`.
- **`a primeira linha tem de ser`:** A planilha exportou com ponto e vírgula. Salve como CSV separado por vírgula.

## Próximos passos

- Acrescente uma coluna de horas de venda, para ver o custo de conquistar cada cliente.
- Rode por cliente em vez de por serviço.

# Mapa do Lucro

[![Mapa do Lucro](guia/assets/banner.jpg)](https://inematds.github.io/mapa-do-lucro/guia/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## O que é

O Mapa do Lucro é um kit gratuito para quem vende serviço, fatura e não vê sobrar. Você anota receita, custos e horas de cada serviço. O programa mostra o lucro por hora, quanto cada serviço pesa na receita e no seu tempo, e o que muda se você levar horas de um para outro. O programa não envia os seus números a ninguém. Ele não faz contabilidade nem diz quanto cobrar.

## 📖 Guia de uso

Guia completo (landing + passo a passo): **https://inematds.github.io/mapa-do-lucro/guia/**

Construir do zero: [PLAYBOOK.md](PLAYBOOK.md)

## Para começar: cole este pedido na sua IA

Abra o Claude Code ou o Codex e cole:

```
Leia o repositório https://github.com/inematds/mapa-do-lucro (o README e o mapa.py). Me explique em linguagem simples o que ele calcula. Não instale nem mude nada antes do meu sim. Depois me pergunte, um por vez, os serviços que eu vendo e, de cada um, a receita, os custos pagos a outros e as horas, sempre do mesmo período. Se eu não souber as horas, me ajude a estimar e marque como estimativa. Monte o arquivo na minha pasta, rode o mapa e me explique o resultado. No fim, sugira duas trocas de horas para eu testar e diga o que precisaria ser verdade para cada uma funcionar. Não invente número meu.
```

**Não tem o Claude Code nem o Codex?** Eles podem exigir assinatura. O [guia](https://inematds.github.io/mapa-do-lucro/guia/) tem uma ficha para comparar dois serviços na própria página, grátis e sem instalar nada.
**Onde baixar?** Não há instalador. O repositório é https://github.com/inematds/mapa-do-lucro.

---

## Instalação técnica

Pré-requisito: **Python 3.8 ou mais novo**, só com a biblioteca padrão. Roda local, sem internet e sem IA.

```bash
git clone https://github.com/inematds/mapa-do-lucro.git
cd mapa-do-lucro
python3 -m unittest discover -s tests
```

Os 11 testes têm de terminar em `OK`.

### Comandos

| Comando | O que faz |
|---|---|
| `python3 mapa.py exemplos/servicos.csv` | mostra o mapa do exemplo |
| `python3 mapa.py exemplos/servicos.csv --mover 40 --de "Projeto sob medida" --para "Workshop para equipe"` | simula uma troca de horas |
| `cp exemplos/servicos.csv meus-servicos.csv` | cria o seu arquivo; troque os nomes e os números |

Saída 0: conta feita. Saída 2: arquivo ou opção com erro, com a explicação.

### Arquivos

| Arquivo | O que tem |
|---|---|
| `mapa.py` | o programa |
| `exemplos/servicos.csv` | 4 serviços com números inventados |
| `tests/test_mapa.py` | 11 testes |

### Como ele decide

- O arquivo tem 4 colunas: `servico,receita,horas,custos`. Use o mesmo período em todas as linhas.
- Número simples, sem ponto de milhar e com ponto nos centavos: `12000` ou `1250.50`. Com ponto de milhar (`12.000`) ou vírgula (`1250,50`), o programa recusa a linha e avisa.
- Custo é o que você paga a outros. O seu tempo entra nas horas.
- A troca supõe que receita e custos acompanham as horas na mesma proporção.

## O processo, do início ao fim

1. 🧠 Anote receita, horas e custos do período. `cp exemplos/servicos.csv meus-servicos.csv`
2. ⚙️ Faça o mapa. `python3 mapa.py meus-servicos.csv`
3. 🧠 Escolha uma troca para testar e rode de novo com `--mover`, `--de` e `--para`.
4. 🧠 Repita no mês seguinte com as horas anotadas.

🧠 você · ⚙️ programa

## Licença

MIT. Conteúdo aberto e gratuito do [INEMA.CLUB](https://inema.club).

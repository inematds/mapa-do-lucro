#!/usr/bin/env python3
"""mapa.py — mostra qual serviço seu dá lucro por hora trabalhada.

Uso: python3 mapa.py servicos.csv [--mover 20 --de "Serviço A" --para "Serviço B"] [--json]
CSV: servico,receita,horas,custos (mesmo período em todas as linhas; número simples, ex.: 12000 ou 1250.50; 12.000 é recusado)
Não usa internet nem IA. Custos = o que você paga a outros; o seu tempo aparece nas horas.
"""
import argparse, csv, json, math, re, sys

CAMPOS = ["servico", "receita", "horas", "custos"]
NUMERO = re.compile(r"-?[0-9]{1,12}(\.[0-9]{1,2})?")  # recusa 60.000, que o Python leria como 60


def ler(caminho):
    with open(caminho, encoding="utf-8-sig", newline="") as f:
        d = csv.DictReader(f)
        if d.fieldnames != CAMPOS:
            raise ValueError("a primeira linha tem de ser: " + ",".join(CAMPOS))
        out, vistos = [], set()
        for i, l in enumerate(d, 2):
            if None in l or None in l.values():  # vírgula decimal cria uma coluna a mais e mudaria a conta
                raise ValueError(f"linha {i}: tem de ter 4 colunas. Nos centavos use ponto (1250.50), não vírgula")
            nome = (l["servico"] or "").strip()
            if not nome or nome in vistos:
                raise ValueError(f"linha {i}: serviço vazio ou repetido")
            vistos.add(nome)
            for k in CAMPOS[1:]:
                if not NUMERO.fullmatch(l[k].strip()):
                    raise ValueError(f"linha {i} ({nome}), {k} = “{l[k]}”: use número simples, sem ponto de milhar e com até 2 casas. Em vez de 60.000, escreva 60000; com centavos, 1250.50")
            r, h, c = (float(l[k]) for k in CAMPOS[1:])
            if r < 0 or c < 0 or h <= 0:
                raise ValueError(f"linha {i} ({nome}): horas acima de zero; receita e custos sem sinal negativo")
            out.append(dict(servico=nome, receita=r, horas=h, custos=c))
    if not out:
        raise ValueError("nenhum serviço no arquivo")
    return out


def mapa(servicos):
    rec = sum(s["receita"] for s in servicos); luc = sum(s["receita"] - s["custos"] for s in servicos)
    hor = sum(s["horas"] for s in servicos); linhas = []
    for s in servicos:
        l = s["receita"] - s["custos"]
        linhas.append({**s, "lucro": l, "lucro_hora": l / s["horas"],
                       "pct_receita": 100 * s["receita"] / rec if rec else 0, "pct_horas": 100 * s["horas"] / hor})
    linhas.sort(key=lambda x: (-x["lucro_hora"], x["servico"]))
    return {"receita": rec, "lucro": luc, "horas": hor, "lucro_hora": luc / hor, "servicos": linhas}


def mover(servicos, horas, de, para):
    por = {s["servico"]: s for s in servicos}
    if de not in por or para not in por or de == para:
        raise ValueError("--de e --para têm de ser dois serviços diferentes do arquivo")
    if not math.isfinite(horas) or not 0 < horas < por[de]["horas"]:
        raise ValueError(f"--mover tem de ser maior que 0 e menor que {por[de]['horas']:g} horas")
    novo = []
    for s in servicos:
        h = s["horas"] + (-horas if s["servico"] == de else horas if s["servico"] == para else 0)
        k = h / s["horas"]
        novo.append(dict(servico=s["servico"], receita=s["receita"] * k, horas=h, custos=s["custos"] * k))
    return novo


def br(v): return f"{round(v) + 0:,}".replace(",", ".")  # round() evita mostrar "-0"


def texto(m):
    s = [f"{'Serviço':<28}{'Lucro/hora':>12}{'Lucro':>12}{'% receita':>11}{'% horas':>9}"]
    s += [f"{x['servico'][:27]:<28}{br(x['lucro_hora']):>12}{br(x['lucro']):>12}{x['pct_receita']:>10.0f}%{x['pct_horas']:>8.0f}%" for x in m["servicos"]]
    return "\n".join(s + [f"{'TOTAL':<28}{br(m['lucro_hora']):>12}{br(m['lucro']):>12}"])


def main(argv=None):
    ap = argparse.ArgumentParser(description="Mostra qual serviço seu dá lucro por hora.")
    ap.add_argument("arquivo"); ap.add_argument("--mover", type=float); ap.add_argument("--de"); ap.add_argument("--para")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args(argv)
    try:
        s = ler(a.arquivo); r = {"hoje": mapa(s)}
        if a.mover is not None or a.de or a.para:
            if a.mover is None or not a.de or not a.para:
                raise ValueError("use --mover, --de e --para juntos")
            r["simulado"] = mapa(mover(s, a.mover, a.de, a.para))
    except (OSError, ValueError) as e:
        print(f"Não deu para calcular: {e}", file=sys.stderr); return 2
    if a.json:
        print(json.dumps(r, ensure_ascii=False, indent=1)); return 0
    print(texto(r["hoje"]))
    if "simulado" in r:
        dif = r["simulado"]["lucro"] - r["hoje"]["lucro"]
        print(f"\nMovendo {a.mover:g} horas de “{a.de}” para “{a.para}”:\n{texto(r['simulado'])}")
        print(f"\nDiferença no lucro: {'+' if round(dif) >= 0 else '-'}{br(abs(dif))}. É uma conta, não uma promessa: ela supõe que você vende as horas novas pelo mesmo valor.")
    return 0


if __name__ == "__main__":
    sys.exit(main())

# Mapa do Lucro

[![Mapa do Lucro](guia/assets/banner-es.jpg)](https://inematds.github.io/mapa-do-lucro/guia/es/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## Qué es

Mapa do Lucro es un kit gratuito para quienes venden servicios, facturan y ven que no les sobra dinero. Anotas los ingresos, los costos y las horas de cada servicio. El programa muestra la ganancia por hora, qué parte de tus ingresos y de tu tiempo representa cada servicio y qué cambia si pasas horas de uno a otro. El programa no comparte tus cifras con nadie. Tampoco lleva tu contabilidad ni te dice cuánto cobrar.

## 📖 Guía de uso

Guía completa (página y pasos detallados): **https://inematds.github.io/mapa-do-lucro/guia/es/**

Para construirlo desde cero: [PLAYBOOK.es.md](PLAYBOOK.es.md)

## Para empezar: pega esta solicitud en tu IA

Abre Claude Code o Codex y pega lo siguiente:

```
Lee el repositorio https://github.com/inematds/mapa-do-lucro (el README y mapa.py). Explícame con palabras sencillas qué calcula. No instales ni cambies nada hasta que te dé permiso. Luego pregúntame qué servicios vendo y, para cada uno, pídeme los ingresos, los costos que pagué a otras personas o empresas y las horas que le dediqué. Pregúntame por un servicio a la vez y usa siempre el mismo período. Si no sé cuántas horas dediqué, ayúdame a estimarlas y márcalas como una estimación. Crea el archivo en mi carpeta, ejecuta el programa y explícame el resultado. Al final, sugiere dos formas de repartir las horas que pueda probar y dime qué tendría que cumplirse para que cada una funcione. No inventes mis cifras.
```

**¿No tienes Claude Code ni Codex?** Es posible que necesites una suscripción. En la misma página de la [guía](https://inematds.github.io/mapa-do-lucro/guia/es/) puedes comparar dos servicios gratis y sin instalar nada.
**¿Dónde lo descargas?** No hay instalador. El repositorio está en https://github.com/inematds/mapa-do-lucro.

---

## Instalación técnica

Requisito: **Python 3.8 o posterior**, solo con la biblioteca estándar. El programa se ejecuta en tu equipo, sin internet ni IA.

```bash
git clone https://github.com/inematds/mapa-do-lucro.git
cd mapa-do-lucro
python3 -m unittest discover -s tests
```

Las 7 pruebas deben terminar con `OK`.

### Comandos

El programa responde en portugués; pídele a tu IA que traduzca la salida.

| Comando | Qué hace |
|---|---|
| `python3 mapa.py exemplos/servicos.csv` | muestra el mapa del ejemplo |
| `python3 mapa.py exemplos/servicos.csv --mover 40 --de "Projeto sob medida" --para "Workshop para equipe"` | simula pasar horas de un servicio a otro |
| `cp exemplos/servicos.csv meus-servicos.csv` | crea tu archivo para que reemplaces los nombres y las cifras |

El código de salida 0 indica que el cálculo se completó. El código 2 indica que hay un error en el archivo o en una opción, y el programa explica el problema.

### Archivos

| Archivo | Qué contiene |
|---|---|
| `mapa.py` | el programa |
| `exemplos/servicos.csv` | 4 servicios con cifras inventadas |
| `tests/test_mapa.py` | 7 pruebas |

### Cómo hace los cálculos

- El archivo tiene 4 columnas: `servico,receita,horas,custos`. Usa el mismo período en todas las filas.
- Escribe los números sin separador de miles y usa un punto para los decimales: `12000` o `1250.50`.
- Los costos son lo que les pagas a otras personas o empresas. Tu tiempo cuenta en las horas.
- La simulación supone que los ingresos y los costos cambian en la misma proporción que las horas.

## El proceso, de principio a fin

1. 🧠 Anota los ingresos, las horas y los costos del período. `cp exemplos/servicos.csv meus-servicos.csv`
2. ⚙️ Genera el mapa. `python3 mapa.py meus-servicos.csv`
3. 🧠 Elige cuántas horas quieres pasar de un servicio a otro y vuelve a ejecutar el programa con `--mover`, `--de` y `--para`.
4. 🧠 Repite el proceso el mes siguiente con las horas que hayas anotado.

🧠 tú · ⚙️ programa

## Licencia

MIT. Contenido abierto y gratuito de [INEMA.CLUB](https://inema.club).

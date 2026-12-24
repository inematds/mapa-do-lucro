# Mapa do Lucro

[![Mapa do Lucro](guia/assets/banner-es.jpg)](https://inematds.github.io/mapa-do-lucro/guia/es/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## Qué es

Mapa do Lucro es un kit gratuito para quienes venden servicios, facturan y ven que al final no les queda dinero. Anotas los ingresos, los costos y las horas de cada servicio. El programa muestra la ganancia por hora, qué parte de tus ingresos y de tu tiempo corresponde a cada servicio y qué cambia si pasas horas de un servicio a otro. El programa no le envía tus cifras a nadie. No lleva tu contabilidad ni te dice cuánto cobrar.

## 📖 Guía de uso

Guía completa (página de presentación + paso a paso): **https://inematds.github.io/mapa-do-lucro/guia/es/**

Para construirlo desde cero: [PLAYBOOK.es.md](PLAYBOOK.es.md)

## Para empezar: pega esta solicitud en tu IA

Abre Claude Code o Codex y pega lo siguiente:

```
Lee el repositorio https://github.com/inematds/mapa-do-lucro (README.es.md y mapa.py). Explícame con palabras sencillas qué calcula. No instales ni cambies nada hasta que te diga que sí. Luego pregúntame qué servicios vendo y, para cada uno, de uno en uno, pregúntame cuáles son los ingresos, los costos que pagué a otras personas o empresas y las horas que dediqué, siempre del mismo período. Si no sé cuántas horas fueron, ayúdame a estimarlas y márcalas como estimación. Crea el archivo en mi carpeta, ejecuta el programa y explícame el resultado. Al final, sugiéreme dos formas de reasignar horas que pueda probar y dime qué tendría que cumplirse para que funcione cada una. No inventes datos sobre mi negocio.
```

**¿No tienes Claude Code ni Codex?** Es posible que necesites una suscripción. En la [guía](https://inematds.github.io/mapa-do-lucro/guia/es/) puedes comparar dos servicios en la misma página, gratis y sin instalar nada.
**¿Dónde lo descargas?** No hay instalador. El repositorio está en https://github.com/inematds/mapa-do-lucro.

## Qué incluye el kit

Este kit te ayuda a descubrir cuál de tus servicios te deja más ganancia por hora y a probar en papel una reasignación de horas antes de ponerte a vender más. Para eso, recibes lo siguiente:

**Qué hace el programa**

- **[Ganancia por hora](mapa.py)**: muestra la ganancia y la ganancia por hora de cada servicio, del que más rinde al que menos rinde, y el total.
- **[Peso en los ingresos y en el tiempo](mapa.py)**: muestra cuánto aporta cada servicio a los ingresos y cuánto ocupa de tus horas, en porcentaje.
- **[Reasignación de horas](mapa.py)**: simula pasar horas de un servicio a otro y muestra la diferencia en la ganancia, suponiendo que vendes al mismo precio.
- **[Revisión de los números](mapa.py)**: rechaza números mal escritos, servicios repetidos u horas en cero y explica qué corregir.

**Qué viene incluido**

- **[Tabla de ejemplo](exemplos/servicos.csv)**: trae 4 servicios con cifras ficticias; la copias y las cambias por las tuyas.
- **[Playbook](PLAYBOOK.es.md)**: enseña a armar el kit desde cero en 5 pasos, con una solicitud lista para que tu IA cree el programa.
- **[Pruebas automáticas](tests/test_mapa.py)**: comprueban en 11 pruebas si los cálculos, la reasignación de horas y los avisos de error funcionan.

---

## Instalación técnica

Requisito previo: **Python 3.8 o posterior**. Solo usa la biblioteca estándar. Se ejecuta en tu equipo, sin internet y sin IA.

```bash
git clone https://github.com/inematds/mapa-do-lucro.git
cd mapa-do-lucro
python3 -m unittest discover -s tests
```

Las 11 pruebas deben terminar con `OK` (correcto).

### Comandos

El programa responde en portugués; pídele a tu IA que traduzca la salida.

| Comando | Qué hace |
|---|---|
| `python3 mapa.py exemplos/servicos.csv` | muestra el mapa del ejemplo |
| `python3 mapa.py exemplos/servicos.csv --mover 40 --de "Projeto sob medida" --para "Workshop para equipe"` | simula el traslado de horas de un servicio a otro |
| `cp exemplos/servicos.csv meus-servicos.csv` | crea tu archivo para que cambies los nombres y las cifras |

Código de salida 0: se completó el cálculo. Código de salida 2: hay un error en el archivo o en una opción, y el programa muestra la explicación.

### Archivos

| Archivo | Qué contiene |
|---|---|
| `mapa.py` | el programa |
| `exemplos/servicos.csv` | 4 servicios con cifras inventadas |
| `tests/test_mapa.py` | 11 pruebas |

### Cómo hace los cálculos

- El archivo tiene 4 columnas: `servico,receita,horas,custos`. Usa el mismo período en todas las filas.
- Escribe el número sin separador de miles y usa un punto para los decimales: `12000` o `1250.50`. Si usas un punto como separador de miles (`12.000`) o una coma decimal (`1250,50`), el programa rechaza la línea y muestra un aviso.
- Los costos son lo que les pagas a otras personas o empresas. Tu tiempo se registra en las horas.
- La simulación supone que los ingresos y los costos cambian en la misma proporción que las horas.

## El proceso, de principio a fin

1. 🧠 Anota los ingresos, las horas y los costos del período. `cp exemplos/servicos.csv meus-servicos.csv`
2. ⚙️ Genera el mapa. `python3 mapa.py meus-servicos.csv`
3. 🧠 Elige cómo quieres reasignar las horas para probar y vuelve a ejecutar el programa con `--mover`, `--de` y `--para`.
4. 🧠 Repite el proceso el mes siguiente con las horas que hayas anotado.

🧠 tú · ⚙️ programa

## Licencia

MIT. Contenido abierto y gratuito de [INEMA.CLUB](https://inema.club).

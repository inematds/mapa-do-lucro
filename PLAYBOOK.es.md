# Playbook: Mapa do Lucro

De una carpeta vacía a un kit que funciona.

## Lo que vas a construir

Una calculadora que te muestra cuánto ganas por cada hora de cada servicio y simula qué pasa si pasas horas de un servicio a otro.

```
tabela de serviços → conferência dos números → lucro por hora e peso → simulação da troca → decisão
```

## Antes de empezar

- Python 3.8 o posterior. Probado en Linux el 22/12/2026.
- Costo: ninguno. Si usas Claude Code o Codex, te sirve la suscripción que ya tienes.

## La estructura final

| Archivo | Para qué sirve |
|---|---|
| `README.md` | presentación y comandos |
| `PLAYBOOK.md` | este manual |
| `mapa.py` | el programa |
| `exemplos/servicos.csv` | 4 servicios con cifras inventadas |
| `tests/test_mapa.py` | 7 pruebas |

## Paso 1: Crear la carpeta

Quién lo hace: 🧠 tú

```bash
mkdir -p mapa-do-lucro/tests mapa-do-lucro/exemplos
cd mapa-do-lucro
git init
```

Verificación: `ls` → aparecen las carpetas que creaste.

## Paso 2: Crear el archivo de ejemplo

Quién lo hace: 🧠 tú

Contenido de `exemplos/servicos.csv`:

```csv
servico,receita,horas,custos
Projeto sob medida,60000,400,36000
Workshop para equipe,24000,60,3000
Consultoria avulsa,9000,30,0
Manutenção mensal,12000,150,1500
```

Verificación: `ls exemplos` → aparece servicos.csv.

## Paso 3: Crear el programa

Quién lo hace: 🤖 Claude Code o Codex

Pega esta instrucción:

```
Crea mapa.py en Python puro. El programa lee un CSV con servico, receita, horas y custos. Rechaza los encabezados distintos, los servicios repetidos, las horas en cero y los números inválidos con un mensaje claro. Muestra la ganancia, la ganancia por hora, el porcentaje de los ingresos y el porcentaje de las horas. Ordena los servicios por ganancia por hora. Con --mover, --de y --para, simula el traslado de horas de un servicio a otro, ajusta los ingresos y los costos en la misma proporción y aclara que el resultado es una estimación.
```

La versión lista está en [`mapa.py`](mapa.py). Compárala con la tuya.

Verificación: `python3 mapa.py --help` → muestra la ayuda del programa.

## Paso 4: Crear las pruebas

Quién lo hace: 🤖 Claude Code o Codex

Copia [`tests/test_mapa.py`](tests/test_mapa.py) del repositorio a la carpeta `tests`. Son 7 pruebas. Si tu programa usa otros nombres de funciones, pídele a la IA que ajuste el programa y conserve las pruebas tal como están.

Verificación: `python3 -m unittest discover -s tests` → termina en `OK`.

## Paso 5: Ejecutar el programa

Quién lo hace: ⚙️ el programa

Verificación: `python3 mapa.py exemplos/servicos.csv` → Workshop para equipe (Taller para el equipo) aparece con 350 por hora y Projeto sob medida (Proyecto a la medida) con 60.

## Ejecución programada

Puedes ejecutar el programa cada vez que necesites tomar una decisión.

## Si algo falla

- **`use número simples` (usa un número simple):** Quita el R$, el punto de miles y la coma. `12.000,00` se convierte en `12000`.
- **`a primeira linha tem de ser` (la primera línea debe ser):** La hoja de cálculo se exportó con punto y coma. Guárdala como CSV separado por comas.

## Próximos pasos

- Agrega una columna de horas de venta para ver cuánto cuesta conseguir cada cliente.
- Ejecuta el programa por cliente en vez de por servicio.

# Playbook: Mapa do Lucro

De una carpeta vacía a un kit que funciona.

## Lo que vas a construir

Una calculadora que muestra cuánto ganas por cada hora de cada servicio y simula qué pasa si pasas horas de un servicio a otro.

```
tabla de servicios → verificación de los números → ganancia por hora y peso → simulación del cambio de horas → decisión
```

## Antes de empezar

- Python 3.8 o posterior. Probado en Linux el 22/12/2026.
- Sin costo. Si usas Claude Code o Codex, te sirve la suscripción que ya tienes.

## La estructura final

| Archivo | Para qué sirve |
|---|---|
| `README.es.md` | presentación y comandos |
| `PLAYBOOK.es.md` | este manual |
| `mapa.py` | el programa |
| `exemplos/servicos.csv` | 4 servicios con cifras inventadas |
| `tests/test_mapa.py` | 11 pruebas |

## Paso 1: Crear la carpeta

🧠 Lo haces tú.

```bash
mkdir -p mapa-do-lucro/tests mapa-do-lucro/exemplos
cd mapa-do-lucro
git init
```

Verifica con `ls`. Deben aparecer las carpetas que creaste.

## Paso 2: Crear el archivo de ejemplo

🧠 Lo haces tú.

Contenido de `exemplos/servicos.csv`:

```csv
servico,receita,horas,custos
Projeto sob medida,60000,400,36000
Workshop para equipe,24000,60,3000
Consultoria avulsa,9000,30,0
Manutenção mensal,12000,150,1500
```

Verifica con `ls exemplos`. Debe aparecer servicos.csv.

## Paso 3: Crear el programa

🤖 Lo hace Claude Code o Codex.

Pega este pedido:

```
Crea mapa.py en Python puro. Debe leer un CSV con las columnas servico, receita, horas y custos. Rechaza un encabezado distinto, un servicio repetido, una cantidad de horas igual a cero, un número inválido y cualquier fila con una columna de más o de menos (esto puede pasar si se usa una coma para separar los centavos). Rechaza también los números con punto como separador de miles, como 60.000, porque Python lo interpretaría como 60. Muestra un mensaje claro en cada caso. Muestra la ganancia, la ganancia por hora, el porcentaje de los ingresos y el porcentaje de las horas, en orden de ganancia por hora. Con --mover, --de y --para, simula el traslado de horas de un servicio a otro y ajusta los ingresos y los costos en la misma proporción. Aclara que es un cálculo, no una promesa.
```

La versión lista está en [`mapa.py`](mapa.py). Compárala con la tuya.

Verifica con `python3 mapa.py --help`. Debe aparecer la ayuda del programa.

## Paso 4: Crear las pruebas

🤖 Lo hace Claude Code o Codex.

Copia [`tests/test_mapa.py`](tests/test_mapa.py) del repositorio a la carpeta `tests`. Son 11 pruebas. Si tu programa usa otros nombres de funciones, pídele a la IA que ajuste el programa y deje las pruebas tal como están.

Verifica con `python3 -m unittest discover -s tests`. La salida debe terminar en `OK` (correcto).

## Paso 5: Ejecutar el programa con los datos de ejemplo

⚙️ Lo hace el programa.

Verifica con `python3 mapa.py exemplos/servicos.csv`. Workshop para equipe (Taller para el equipo) aparece con 350 por hora y Projeto sob medida (Proyecto a medida), con 60 por hora.

## Programación automática

No hace falta. Puedes ejecutar el programa cuando quieras tomar una decisión.

## Si algo falla

- **`use número simples` (usa un número simple)**. Quita el R$, el punto de miles y la coma. `12.000,00` se convierte en `12000`.
- **`a primeira linha tem de ser` (la primera línea debe ser)**. La hoja de cálculo se exportó con punto y coma. Guárdala como CSV separado por comas.

## Próximos pasos

- Agrega una columna con las horas dedicadas a ventas para ver cuánto cuesta conseguir a cada cliente.
- Ejecuta el programa con datos por cliente en vez de por servicio.

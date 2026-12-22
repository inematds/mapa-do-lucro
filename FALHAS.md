# Falhas

| data | o que quebrou | menor correção | prompt \| infra |
|---|---|---|---|
| 2026-12-22 | a ficha lia 60.000 como 60 e 1250,50 como 125050 (campo `type="number"`), e o programa lia 60.000 como 60; os testes preenchiam o campo com número pronto e não viam | campo de texto com leitor próprio que recusa o ambíguo; `mapa.py` recusa ponto de milhar; teste com texto digitado e resultado calculado fora da página | prompt |
| 2026-12-22 | a frase do resultado ficou invisível: a classe `veredito` já existia no modelo com opacidade zero | classe com nome próprio e teste de visibilidade | prompt |

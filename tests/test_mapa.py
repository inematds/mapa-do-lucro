import sys, tempfile, unittest
from pathlib import Path
R = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(R))
import mapa as m
CAB = "servico,receita,horas,custos\n"

class T(unittest.TestCase):
    def ler(self, txt):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "s.csv"; p.write_text(txt); return m.ler(p)
    def test_exemplo(self):
        r = m.mapa(m.ler(R / "exemplos/servicos.csv"))
        self.assertEqual([round(x["lucro_hora"]) for x in r["servicos"]], [350, 300, 70, 60])
        self.assertEqual((r["receita"], r["lucro"], r["horas"]), (105000, 64500, 640))
        self.assertEqual(r["servicos"][-1]["servico"], "Projeto sob medida")
    def test_mover_mantem_horas(self):
        s = m.ler(R / "exemplos/servicos.csv"); n = m.mapa(m.mover(s, 40, "Projeto sob medida", "Workshop para equipe"))
        self.assertAlmostEqual(n["horas"], 640); self.assertAlmostEqual(n["lucro"], 64500 - 40*60 + 40*350)
    def test_mover_invalido(self):
        s = self.ler(CAB + "a,10,5,1\nb,10,5,1\n")
        for x in ((5,"a","b"), (0,"a","b"), (1,"a","a"), (1,"a","c"), (float("nan"),"a","b")):
            with self.assertRaises(ValueError): m.mover(s, *x)
    def test_prejuizo(self): self.assertEqual(m.mapa(self.ler(CAB + "a,10,2,30\n"))["lucro_hora"], -10)
    def test_receita_zero(self): self.assertEqual(m.mapa(self.ler(CAB + "a,0,2,0\n"))["servicos"][0]["pct_receita"], 0)
    def test_csv_ruim(self):
        for t in ("x,y\n1,2\n", CAB, CAB + "a,1,0,0\n", CAB + "a,-1,1,0\n", CAB + "a,mil,1,0\n", CAB + "a,nan,1,0\n", CAB + "a,1,1,0\na,1,1,0\n"):
            with self.assertRaises(ValueError): self.ler(t)
    def test_virgula_nos_centavos_e_recusada(self):
        for l in ("Arte,1250,50,10,200\n", "Arte,1250,50\n", 'Arte,"1250,50",10,200\n'):
            with self.assertRaises(ValueError): self.ler(CAB + l)
        self.assertEqual(self.ler(CAB + "Arte,1250.50,10,200\n")[0]["receita"], 1250.5)
    def test_ponto_de_milhar_e_recusado(self):
        for n in ("60.000", "1.250.000", "1.125", "1e5", "1_000", "inf", "R$ 100", ""):
            with self.assertRaises(ValueError, msg=n) as e: self.ler(CAB + f"Projeto,{n},400,0\n")
            self.assertIn("60000", str(e.exception))
    def test_numeros_aceitos(self):
        s = self.ler(CAB + "a,60000,7.5,0\nb, 1250.5 ,0.25,1250.50\n")
        self.assertEqual([(x["receita"], x["horas"], x["custos"]) for x in s], [(60000, 7.5, 0), (1250.5, .25, 1250.5)])
    def test_nunca_mostra_menos_zero(self): self.assertEqual((m.br(-0.4), m.br(-1234.6)), ("0", "-1.235"))
    def test_opcoes_juntas(self): self.assertEqual(m.main([str(R / "exemplos/servicos.csv"), "--mover", "5"]), 2)

if __name__ == "__main__": unittest.main()

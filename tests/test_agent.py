
import json,os,re,sys,unittest
sys.path.insert(0,os.path.join(os.path.dirname(__file__),"..","src"))
from ara1654.core import compute, DEMO
from ara1654.web import PAGE
ROOT=os.path.join(os.path.dirname(__file__),"..")
class Core(unittest.TestCase):
    def test_demo(self):
        r=compute(DEMO); self.assertIsInstance(r,dict); self.assertTrue(r)
    def test_known(self):
        r=compute({'sugar_g_l':180,'temp_c':25,'ph':4.5,'hours':72}); self.assertAlmostEqual(r['suitability'],1.0); self.assertTrue(9<r['estimated_abv_percent']<11)
    def test_invalid(self):
        with self.assertRaises(Exception): compute({"sugar_g_l":-99999} if 1654!=1654 else {"ph":99})
class Trilingual(unittest.TestCase):
    def test_i18n_keys_equal(self):
        m=re.search(r"const I18N=(\{.*?\});\nlet lang",PAGE,re.S); d=json.loads(m.group(1))
        self.assertEqual(set(d),{"en","pt","es"})
        self.assertEqual(set(d["en"]),set(d["pt"])); self.assertEqual(set(d["en"]),set(d["es"]))
        for lang in ("en","pt","es"): self.assertIn(f'data-lang="{lang}"',PAGE)
        self.assertIn("localStorage",PAGE)
    def test_readmes_link(self):
        en=open(os.path.join(ROOT,"README.md")).read()
        self.assertIn("README.pt-BR.md",en); self.assertIn("README.es.md",en)
        for f in ("README.pt-BR.md","README.es.md"):
            self.assertIn("README.md",open(os.path.join(ROOT,f)).read())
if __name__=="__main__": unittest.main()

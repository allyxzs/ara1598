
import json,os,re,sys,unittest
sys.path.insert(0,os.path.join(os.path.dirname(__file__),"..","src"))
from clinic_planner.core import DEMO,analyze,metrics
from clinic_planner.web import PAGE
from clinic_planner.grafico import svg
class Core(unittest.TestCase):
 def test_demo_total(self):self.assertGreater(analyze(DEMO)["total"],0)
 def test_metrics(self):self.assertTrue(all(v>=0 for _,v in metrics(analyze(DEMO))))
 def test_grafico_deterministic(self):self.assertEqual(svg(metrics(analyze(DEMO))),svg(metrics(analyze(DEMO))))

 def test_top_is_highest_score(self):self.assertEqual(analyze(DEMO)["scheduled"][0]["id"],"C-04")
 def test_capacity(self):
  r=analyze(DEMO);self.assertEqual(r["scheduled_count"],4);self.assertEqual(r["waitlist_count"],3)
 def test_missing_docs(self):self.assertEqual(analyze(DEMO)["missing_documents"],["C-02","C-07"])

class I18n(unittest.TestCase):
 def test_selector_and_storage(self):
  for s in ["data-l=\"en\"","data-l=\"pt\"","data-l=\"es\"","localStorage","EN","PT","ES"]:self.assertIn(s,PAGE)
 def test_dict_keys_equal(self):
  m=re.search(r"const I18N=(\{.*?\});\nlet lang",PAGE,re.S);d=json.loads(m.group(1))
  self.assertEqual(set(d),{"en","pt","es"});self.assertEqual(set(d["en"]),set(d["pt"]));self.assertEqual(set(d["en"]),set(d["es"]))
 def test_readmes_link(self):
  root=os.path.join(os.path.dirname(__file__),"..")
  for f in ["README.md","README.pt-BR.md","README.es.md"]:
   txt=open(os.path.join(root,f),encoding="utf-8").read()
   for link in ["README.md","README.pt-BR.md","README.es.md"]:self.assertIn(link,txt)
   self.assertIn("demo.gif",txt)
if __name__=="__main__":unittest.main()

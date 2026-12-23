import ast, heapq, json, math, unittest
from collections import deque
from pathlib import Path
NB=json.loads((Path(__file__).resolve().parents[1]/"VoiceTrace_MVP.ipynb").read_text())
class NotebookTests(unittest.TestCase):
    def test_syntax(self):
        for c in NB["cells"]:
            s="".join(c["source"])
            if c["cell_type"]=="code" and not s.startswith("%"): ast.parse(s)
    def test_graphs(self):
        s=next("".join(c["source"]) for c in NB["cells"] if c["cell_type"]=="code" and "def bfs_components" in "".join(c["source"]))
        funcs=[n for n in ast.parse(s).body if isinstance(n,ast.FunctionDef)]
        scope=dict(heapq=heapq,math=math,deque=deque)
        exec(compile(ast.Module(body=funcs,type_ignores=[]),"<notebook>","exec"),scope)
        g={"a":{"b":.1,"c":.8},"b":{"a":.1,"c":.2},"c":{"a":.8,"b":.2},"isolated":{}}
        self.assertEqual(scope["bfs_components"](g),[["a","b","c"],["isolated"]])
        cost,path=scope["dijkstra"](g,"a","c")
        self.assertEqual(path,["a","b","c"])
        self.assertAlmostEqual(cost,.3)
        self.assertEqual(scope["dijkstra"](g,"a","isolated"),(math.inf,[]))
        self.assertEqual(scope["dijkstra"](g,"a","a"),(0.0,["a"]))
if __name__=="__main__": unittest.main()

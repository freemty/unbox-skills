#!/usr/bin/env python3
import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

SCRIPT=Path(__file__).resolve().parents[1]/'scripts/graph_sync.py'
spec=importlib.util.spec_from_file_location('graph_sync',SCRIPT)
graph=importlib.util.module_from_spec(spec)
spec.loader.exec_module(graph)

class Graph(unittest.TestCase):
    def test_dry_run_idempotence_manual_preservation(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d); profiles=root/'profiles'; profiles.mkdir()
            (profiles/'alex-lee-robotics.md').write_text('# Alex Lee\n## 身份锚点\n- 现职: Robotics Lab\n## 师门\n### 导师\n- Jane Smith\n')
            (profiles/'alex-lee-biology.md').write_text('# Alex Lee\n## 身份锚点\n- 现职: Biology Lab\n')
            original={'nodes':[{'id':'manual','name':'User-curated entity','note':'keep me'}],'edges':[],'custom':'retained'}
            target=root/'graph.json'; target.write_text(json.dumps(original))
            before=target.read_bytes()
            def run(*flags):
                return subprocess.run([sys.executable,str(SCRIPT),'--root',str(root),*flags],capture_output=True,text=True)
            result=run('--dry-run')
            self.assertEqual(result.returncode,0,result.stderr)
            self.assertEqual(target.read_bytes(),before)
            self.assertEqual(run().returncode,0)
            first=json.loads(target.read_text())
            ids={n['id'] for n in first['nodes']}
            self.assertTrue({'manual','alex-lee-robotics','alex-lee-biology'} <= ids)
            self.assertEqual(first['custom'],'retained')
            self.assertTrue(all('Candidate from profiles/' in e['evidence'] for e in first['edges']))
            self.assertEqual(run().returncode,0)
            self.assertEqual(json.loads(target.read_text()),first)
    def test_missing_root_and_malformed_data(self):
        result=subprocess.run([sys.executable,str(SCRIPT)],capture_output=True)
        self.assertNotEqual(result.returncode,0)
        with tempfile.TemporaryDirectory() as d:
            root=Path(d); (root/'profiles').mkdir()
            target=root/'graph.json'; target.write_text('{invalid')
            result=subprocess.run([sys.executable,str(SCRIPT),'--root',str(root)],capture_output=True)
            self.assertNotEqual(result.returncode,0)
            self.assertEqual(target.read_text(),'{invalid')
    def test_no_invented_relationship(self):
        self.assertEqual(graph.extract_from_overviews(),[])
        self.assertEqual(graph.extract_edges_from_section('- Jane Smith','alex-lee'),[])
        edges=graph.extract_edges_from_section('### 导师的导师\n- Jane Smith','alex-lee')
        self.assertEqual(edges[0]['type'],'grand-advisor')

if __name__=='__main__':
    unittest.main()

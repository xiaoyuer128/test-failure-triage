import unittest
import tempfile
from pathlib import Path
import test_triage

class Hardening(unittest.TestCase):
    def test_retained_evidence_only(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp);report=root/'report.xml'
            report.write_text('<testsuite><testcase><failure message="'+'a'*17000+'">'+'x'*16001+'\nsecret.py:1: AssertionError</failure></testcase></testsuite>',encoding='utf-8')
            result=test_triage.api.analyze(report,root)
            evidence=result['failures'][0]['evidence'][0]
            self.assertEqual(evidence['locations'],[])
            self.assertTrue(evidence['message_truncated'])
            self.assertEqual(len(evidence['message']),16000)

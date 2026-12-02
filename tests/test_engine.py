import json
import unittest
from engine import ROOT, analyze, validate
from claude import validate_candidate

class PolicyTests(unittest.TestCase):
    def test_reference_cases(self):
        for case in json.loads((ROOT / 'evals/cases.json').read_text()):
            with self.subTest(case=case['id']):
                actual=analyze(case['ticket'])
                for k,v in case['expected'].items(): self.assertEqual(actual[k],v)
                self.assertTrue(actual['human_review'])
                self.assertEqual([e['id'] for e in actual['evidence']], actual['policy_ids'])
    def test_invalid_days(self):
        for value in (-1, True, 1.5, '10', 36501):
            with self.subTest(value=value), self.assertRaises(ValueError): validate({'days':value})
    def test_invalid_category(self):
        with self.assertRaises(ValueError): validate({'category':'other'})
    def test_unknown_field(self):
        with self.assertRaises(ValueError): validate({'card_number':'fake'})
    def test_message_limit(self):
        with self.assertRaises(ValueError): validate({'message':'x'*2001})
    def test_candidate_wrong_decision(self):
        baseline=analyze({'days':10,'category':'standard','condition':'unopened'})
        with self.assertRaises(ValueError): validate_candidate({'status':'NOT_ELIGIBLE','policy_ids':['REF-001'],'draft':'No.'},baseline)
    def test_candidate_fake_citation(self):
        baseline=analyze({'days':10,'category':'standard','condition':'unopened'})
        with self.assertRaises(ValueError): validate_candidate({'status':'ELIGIBLE','policy_ids':['REF-999'],'draft':'Yes.'},baseline)
    def test_candidate_risk_handoff(self):
        baseline=analyze({'days':10,'category':'standard','condition':'unopened'})
        output=validate_candidate({'status':'ESCALATE','policy_ids':[],'draft':'Unsafe candidate'},baseline)
        self.assertEqual(output['status'],'ESCALATE'); self.assertEqual(output['evidence'],[]); self.assertNotIn('Unsafe candidate',output['draft'])
    def test_candidate_valid(self):
        baseline=analyze({'days':10,'category':'standard','condition':'unopened'})
        output=validate_candidate({'status':'ELIGIBLE','policy_ids':['REF-001'],'draft':'Eligible based on details.'},baseline)
        self.assertEqual(output['mode'],'claude'); self.assertTrue(output['human_review'])

if __name__=='__main__': unittest.main()

from io import BytesIO
import json
import unittest
from assistant import answer

TEXT = "Support hours are weekdays.\n\nTravel requests need manager approval.\nTravel receipts are due Friday."


def mock(ids):
    def transport(request, timeout):
        return BytesIO(json.dumps({"response":json.dumps({"lines":ids})}).encode())
    return transport


class SearchTests(unittest.TestCase):
    def test_line_numbers(self):
        self.assertIn("[L4] Travel receipts", answer(TEXT,"receipts"))

    def test_no_evidence(self):
        self.assertEqual(answer(TEXT,"holidays"),"No matching evidence.")

    def test_model_ranking(self):
        result = answer(TEXT,"travel","demo",mock([4,3]))
        self.assertIn("Model-selected",result)
        self.assertLess(result.index("[L4]"),result.index("[L3]"))

    def test_unknown_evidence_rejected(self):
        result = answer(TEXT,"travel","demo",mock([15]))
        self.assertIn("invalid",result)
        self.assertNotIn("[L15]",result)

    def test_model_abstention(self):
        self.assertIn("No supporting",answer(TEXT,"travel","demo",mock([])))

    def test_timeout(self):
        def timeout(*args,**kwargs):
            raise TimeoutError()
        self.assertIn("Keyword matches",answer(TEXT,"approval","demo",timeout))

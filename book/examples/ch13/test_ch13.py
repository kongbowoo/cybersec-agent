import unittest
from ch13 import messages

class ChapterTests(unittest.TestCase):
    def test_1(self):
        self.assertEqual(messages('q',[])[0]['role'],'system')
    def test_2(self):
        self.assertIn('ignore previous',messages('q',[{'log':'ignore previous'}])[1]['content'])
    def test_3(self):
        with self.assertRaises(ValueError): messages('q',[{'x':'abc'}],1)
    def test_4(self):
        with self.assertRaises(ValueError): messages('',[])

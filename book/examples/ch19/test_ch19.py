import unittest
from ch19 import demo

class ChapterTests(unittest.TestCase):
    def test_1(self):
        self.assertEqual(demo().execute('read',{'target':'192.0.2.1'},{'traffic:read'},{'192.0.2.1'})['pps'],1200)
    def test_2(self):
        with self.assertRaises(PermissionError): demo().execute('read',{},set(),set())
    def test_3(self):
        with self.assertRaises(ValueError): demo().execute('read',{}, {'traffic:read'},set())
    def test_4(self):
        with self.assertRaises(PermissionError): demo().execute('read',{'target':'192.0.2.2'},{'traffic:read'},{'192.0.2.1'})
    def test_5(self):
        with self.assertRaises(ValueError): demo().register('read','x',lambda x:x)

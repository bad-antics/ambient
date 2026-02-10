import unittest,sys,os
sys.path.insert(0,os.path.join(os.path.dirname(__file__),"..","src"))
from ambient.core import AmbientGenerator

class TestAmbient(unittest.TestCase):
    def test_preset(self):
        a=AmbientGenerator()
        r=a.get_preset("rain")
        self.assertEqual(r["mood"],"calm")
    def test_tone(self):
        a=AmbientGenerator()
        r=a.generate_tone(440,100)
        self.assertEqual(r["frequency"],440)
        self.assertGreater(r["samples"],0)
    def test_noise(self):
        a=AmbientGenerator()
        w=a.generate_noise("white",100)
        self.assertEqual(len(w),100)
        p=a.generate_noise("pink",100)
        self.assertEqual(len(p),100)

if __name__=="__main__": unittest.main()

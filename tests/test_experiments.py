import importlib.util, pathlib, unittest
ROOT=pathlib.Path(__file__).resolve().parents[1]
def load(folder):
    path=ROOT/"experiments"/folder/"main.py"
    spec=importlib.util.spec_from_file_location(folder.replace("-","_"),path)
    mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod);return mod
class ExperimentTests(unittest.TestCase):
    def test_water(self):
        m=load("experiment-01-water-hardness")
        self.assertAlmostEqual(m.calculate_hardness(10,.01,50),200)
        self.assertEqual(m.category(50),"Soft")
    def test_boiler(self):
        m=load("experiment-02-boiler-treatment")
        self.assertEqual(m.estimate_chemicals(1000,100,50),(37000,106000))
    def test_lubricants(self):
        m=load("experiment-03-lubricants")
        self.assertAlmostEqual(m.viscosity_ratio(100,10),10)
        self.assertTrue(m.validate_points(200,220))
    def test_polymers(self):
        m=load("experiment-04-polymer-classification")
        self.assertEqual(m.POLYMERS["PVC"][0],"Thermoplastic")
        self.assertEqual(m.POLYMERS["PLA"][0],"Biodegradable thermoplastic")
    def test_elements(self):
        m=load("experiment-05-electronic-configuration")
        self.assertEqual(m.element_data(8)[0],"O")
        self.assertEqual(m.element_data(20)[3],4)
    def test_wavelength(self):
        m=load("experiment-06-wavelength-conversion")
        f,wn=m.convert_wavelength(.5)
        self.assertAlmostEqual(f,5.99584916e14,delta=1e7)
        self.assertAlmostEqual(wn,20000)
    def test_beer_lambert(self):
        m=load("experiment-07-beer-lambert-law")
        self.assertAlmostEqual(m.concentration(.5,1000,1),.0005)
    def test_ir(self):
        m=load("experiment-08-ir-functional-groups")
        self.assertTrue(m.identify_group(1700).startswith("C=O"))
        self.assertEqual(m.identify_group(3400),"O-H")
        self.assertEqual(m.identify_group(2920),"C-H")
if __name__=="__main__": unittest.main()

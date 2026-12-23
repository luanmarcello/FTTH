import unittest
from ftth_toolkit.core import WorkOrder, Technician, Stop, productivity, roster, plan_route

class ProductivityTests(unittest.TestCase):
    def test_weighted_completed_only(self):
        r = productivity([WorkOrder("1","install","completed","A"),
                          WorkOrder("2","repair","completed","A"),
                          WorkOrder("3","repair","pending","B")], {"install":1,"repair":0.75})
        self.assertEqual(r["total"], "1.75")
        self.assertEqual(r["average"], "1.75")
        self.assertEqual(r["eligible_technicians"], 1)
    def test_include_zero(self):
        r = productivity([WorkOrder("1","install","completed","A"),
                          WorkOrder("2","install","pending","B")], {"install":1}, include_zero=True)
        self.assertEqual(r["average"], "0.50")
    def test_empty(self):
        self.assertEqual(productivity([], {})["average"], "0.00")
    def test_duplicate(self):
        order = WorkOrder("1","a","completed","A")
        with self.assertRaises(ValueError): productivity([order, order], {"a":1})
    def test_unknown_kind(self):
        with self.assertRaises(ValueError): productivity([WorkOrder("1","a","completed","A")], {})
    def test_unknown_status(self):
        with self.assertRaises(ValueError): productivity([WorkOrder("1","a","bad","A")], {})
    def test_negative_and_nonfinite_weights(self):
        for val in [-1,"NaN","Infinity"]:
            with self.subTest(val=val), self.assertRaises(ValueError): productivity([], {"a":val})
    def test_missing_technician(self):
        with self.assertRaises(ValueError): productivity([WorkOrder("1","a","completed")], {"a":1})
    def test_invalid_target(self):
        with self.assertRaises(ValueError): productivity([], {}, target=0)
    def test_target_count(self):
        self.assertEqual(productivity([WorkOrder("1","a","completed","A")], {"a":3})["met_target"],1)

class RosterTests(unittest.TestCase):
    def test_availability(self):
        r = roster([Technician("A","active"),Technician("B","off"),Technician("C","unavailable")])
        self.assertEqual(r["active_percent"], 33.33)
        self.assertEqual(r["total"],3)
    def test_empty(self):
        self.assertEqual(roster([])["active_percent"],0)
    def test_invalid_status(self):
        with self.assertRaises(ValueError): roster([Technician("A","unknown")])
    def test_duplicate(self):
        with self.assertRaises(ValueError): roster([Technician("A","active"),Technician("A","off")])

class RouteTests(unittest.TestCase):
    def test_priority_then_distance(self):
        r = plan_route([Stop("A",1,0),Stop("B",2,0,1),Stop("C",3,0,1)])
        self.assertEqual(r["route"], ["B","C","A"])
        self.assertEqual(r["distance_units"], 5)
    def test_capacity(self):
        r = plan_route([Stop("A",1,0),Stop("B",2,0)],capacity=1)
        self.assertEqual(r["unassigned"],["B"])
    def test_zero_capacity(self):
        self.assertEqual(plan_route([Stop("A",1,0)],capacity=0)["route"],[])
    def test_empty(self):
        self.assertEqual(plan_route([])["distance_units"],0)
    def test_tie_break(self):
        self.assertEqual(plan_route([Stop("B",1,0),Stop("A",-1,0)])["route"][0],"A")
    def test_invalid_coordinates(self):
        with self.assertRaises(ValueError): Stop("A",float("nan"),0)
    def test_invalid_capacity(self):
        with self.assertRaises(ValueError): plan_route([],capacity=-1)
    def test_duplicates(self):
        with self.assertRaises(ValueError): plan_route([Stop("A",0,0),Stop("A",1,0)])

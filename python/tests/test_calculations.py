import unittest

from aerowing.atmosphere import isa_troposphere
from aerowing.geometry import trapezoidal_wing
from aerowing.aerodynamics import (
    induced_drag_coefficient,
    stall_speed,
    wing_area_from_lift,
)


class TestAtmosphere(unittest.TestCase):
    def test_sea_level_density(self):
        self.assertAlmostEqual(isa_troposphere(0).density_kg_m3, 1.225, places=2)

    def test_density_decreases_with_altitude(self):
        self.assertLess(isa_troposphere(7000).density_kg_m3,
                        isa_troposphere(0).density_kg_m3)

    def test_rejects_out_of_range_altitude(self):
        with self.assertRaises(ValueError):
            isa_troposphere(12000)


class TestWingGeometry(unittest.TestCase):
    def test_known_project_geometry(self):
        wing = trapezoidal_wing(17.729808993169, 9.0, 0.4)
        self.assertAlmostEqual(wing.span_m, 12.6320, places=3)
        self.assertAlmostEqual(wing.root_chord_m, 2.0051, places=3)
        self.assertAlmostEqual(wing.tip_chord_m, 0.8020, places=3)
        self.assertAlmostEqual(wing.mean_aerodynamic_chord_m, 1.4895, places=3)

    def test_rejects_invalid_taper(self):
        with self.assertRaises(ValueError):
            trapezoidal_wing(10.0, 8.0, 0.0)


class TestAerodynamics(unittest.TestCase):
    def test_wing_area_from_lift(self):
        area = wing_area_from_lift(44145.0, 1.0, 100.0, 0.5)
        self.assertAlmostEqual(area, 17.658)

    def test_stall_speed_uses_passed_density(self):
        sea_level = stall_speed(44145.0, 17.73, 2.0, 1.225)
        altitude = stall_speed(44145.0, 17.73, 2.0,
                               isa_troposphere(7000).density_kg_m3)
        self.assertGreater(altitude, sea_level)

    def test_induced_drag(self):
        value = induced_drag_coefficient(0.5, 9.0, 0.82)
        self.assertAlmostEqual(value, 0.01077, places=4)

    def test_rejects_zero_density(self):
        with self.assertRaises(ValueError):
            stall_speed(1000.0, 10.0, 1.5, 0.0)


if __name__ == "__main__":
    unittest.main()

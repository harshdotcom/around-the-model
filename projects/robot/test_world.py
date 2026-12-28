import unittest
from world import World


class Robot(unittest.TestCase):
    def test_same_seed_same_world(self):
        self.assertEqual(World(3).cup, World(3).cup)

    def test_force_only_when_held(self):
        w = World(1); w.grasp(); self.assertEqual(w.force(), 0.0)
        w.hand = w.cup; w.grasp(); self.assertGreater(w.force(), 1)

    def test_hand_stays_on_the_rail(self):
        w = World(2); w.move(1000); self.assertEqual(w.hand, 100); w.move(-1000); self.assertEqual(w.hand, 0)


if __name__ == "__main__":
    unittest.main()

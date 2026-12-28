import random
class World:
    """A gripper on a rail of 100 cm. The camera is not exact, the motor is not either."""
    def __init__(self, seed, person=None):
        self.r = random.Random(seed); self.hand, self.cup, self.held, self.person, self.time = 0.0, self.r.uniform(30, 90), False, person, 0
    def camera(self): return {"hand": self.hand, "cup": self.cup + self.r.gauss(0, 1.5), "person": self.person}
    def move(self, cm): self.hand += cm * self.r.uniform(0.9, 1.1); self.time += 1; self.hand = max(0, min(100, self.hand))
    def grasp(self): self.time += 1; self.held = abs(self.hand - self.cup) < 2.0
    def force(self): return 3.1 if self.held else 0.0                    # newtons: is something really in the hand?

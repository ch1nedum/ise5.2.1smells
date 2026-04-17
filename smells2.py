class Nose:
    """
    Creates a nose that can smell.
    A robot nose uses air tank capacity to smell.
    A human nose cannot smell while its immune response is active.
    """

    DEFAULT_AIR_TANK_CAPACITY_LITERS = 20

    def __init__(self, allergies=None, is_robot=False, air_tank_capacity_liters=DEFAULT_AIR_TANK_CAPACITY_LITERS):
        self.smelled_smells = set()
        self.immune_response = False
        self.is_robot = is_robot
        self.allergies = allergies or []
        self.air_tank_capacity_liters = air_tank_capacity_liters
        self.current_air_tank_level = 0

    def smell(self, odor):
        if self.is_robot:
            self._smell_as_robot(odor)
        else:
            self._smell_as_human(odor)

    def _smell_as_robot(self, odor):
        if self.current_air_tank_level >= self.air_tank_capacity_liters:
            raise RuntimeError("Robot nose cannot smell when air tank is full.")

        self.smelled_smells.add(odor)
        self.current_air_tank_level += 1

    def _smell_as_human(self, odor):
        if self.immune_response:
            raise RuntimeError("Nose cannot smell when immune response is active.")

        if odor in self.allergies:
            self.immune_response = True
            return

        self.smelled_smells.add(odor)

    def rest(self):
        self.immune_response = False
        self.current_air_tank_level = 0

    def get_smelled_smells(self):
        return self.smelled_smells.copy()


if __name__ == "__main__":
    print("Run `pytest tests/smells2_test.py` instead.")
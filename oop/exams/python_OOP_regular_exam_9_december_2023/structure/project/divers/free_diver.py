from project.divers.base_diver import BaseDiver


class FreeDiver(BaseDiver):
    def __init__(self, name: str):
        super().__init__(name, 120)

    def miss(self, time_to_catch: int):
        value_for_reducing = round(time_to_catch  * 0.60)
        if self.oxygen_level < value_for_reducing:
            self.oxygen_level = 0
        else:
            self.oxygen_level -= value_for_reducing
        if self.oxygen_level == 0:
            self.has_health_issue = True

    def renew_oxy(self):
        self.oxygen_level = 120



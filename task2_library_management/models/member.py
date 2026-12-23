from task2_library_management.models.person import Person


class Member(Person):
    def __init__(self, name, member_id):
        super().__init__(name)
        self.member_id = member_id
        self.__fine_amount = 0

    def get_role(self):
        return "Library Member"

    def add_fine(self, amount):
        if amount > 0:
            self.__fine_amount += amount

    def get_fine_amount(self):
        return self.__fine_amount

    def pay_fine(self, amount):
        if amount <= 0:
            print("Enter a valid fine amount.")
        elif amount > self.__fine_amount:
            print("Amount is greater than the pending fine.")
        else:
            self.__fine_amount -= amount
            print(f"Fine paid: {amount}")

class User:
    def __init__(self, first_name, last_name, ID, status= "inactive" ):
        self.first_name = first_name
        self.last_name = last_name
        self.ID = ID
        self.status = status
    
    def output(self):
        print(f"First name: {self.first_name}")
        print(f"Last name: {self.last_name}")
        print(f"Membership ID: {self.ID}")
        print(f"Membership status: {self.status}")
        print("---------------------------")
import random
# 5. Write a Class ‘Trainʼ which has methods to book a ticket, get status (no of seats) and get
# fare information of train running under Indian Railways.
class train:
    def __init__(self, name):
        self.name = name
        print("processing the train app")
    def book_ticket(self):
        random_no = random.randint(1,100)
        ticket_number = f"{self.name}_{random_no}"
        return ticket_number
    def get_status(self):
        return random.choice(1,10)
    def fare_info(self):
        return "fare info"


name = input("what is your name: ")
pune_deh = train(name)


print(f"Your booking ticket is : {pune_deh.book_ticket()}")
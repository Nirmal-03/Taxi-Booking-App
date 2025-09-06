class Taxi:
    def __init__(self,tid):
        self.tid=tid
        self.freetime=0
        self.location="A"
        self.earning=0
        self.trip=[]
    def assign_taxi(self,freetime,location,earning,bookings):
        self.freetime=freetime
        self.location=location
        self.earning=earning
        self.trip.append(bookings)
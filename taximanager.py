from taxi import Taxi
from booking import Booking
class Taximanager:
    def __init__(self,n):
        self.taxis=[Taxi(i) for i in range(1,n+1)]
        self.bookingid=1
    def freetime(self,pickup,drop,ptime):
        t=ptime+abs(ord(drop)-ord(pickup))
        return t
    def fare(self,pickup,drop):
        value=abs(ord(drop)-ord(pickup))*15
        amount,distance=100+(value-5)*10,value
        return amount,distance
    def taxi_booking(self,cid,pickup,drop,ptime):
        no_trips=[i for i in self.taxis if len(i.trip)==0]
        if no_trips:
            print("Taxi can be alloted")
            chosen=no_trips[0]
        else:
            available=[i for i in self.taxis if i.location==pickup and i.freetime<ptime]
            if len(available)!=0:
                if len(available)>1:
                    available.sort(key=lambda x:x.earning)
                print("Taxi can be alloted")
                chosen=available[0]
            else:
                available=[i for i in self.taxis if i.freetime<ptime]
                if available:
                    available.sort(key=lambda x:(abs(ord(x.location)-ord(pickup)),x.earning))
                    print("Taxi can be alloted")
                    chosen=available[0]
                else:
                    print("taxi booking rejected")
        ft=self.freetime(pickup,drop,ptime)
        amount,distance=self.fare(pickup,drop)
        bid=self.bookingid
        books=Booking(bid,cid,pickup,drop,ptime)
        self.bookingid+=1
        print(f"taxi {chosen.tid} can be alloted")
        chosen.assign_taxi(ft,drop,amount,books)
    def details(self):
        for i in self.taxis:
            print(f"Taxi-{i.tid}",end=" ")
            print(f"Total Earning-{i.earning}")
            print(f"{"bid":>10} {"cid":>15} {"pick":>20} {"drop":>25} {"ptime":<8}" )
            for j in i.trip:
                print(f"{j.bid:>10} {j.cid:>15} {j.pickup:>20} {j.drop:>25} {j.ptime:<8}" )
    


    
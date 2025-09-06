from taximanager import Taximanager
class main:
    manager=Taximanager(4)
    main={1:"Book-Taxi",2:"Display_details",3:"Exit"}
    while True:
        for i,j in main.items():
            print(f"{i}:{j}",end=" ")
        print()
        ch=int(input("enter the choice:"))
        if ch == 1:
            cid=input("Customer ID:")
            pickup=input("Pickup Point:")
            drop=input("Drop Point:")
            ptime=int(input("Pickup Time:"))
            manager.taxi_booking(cid,pickup,drop,ptime)
        elif ch==2:
            manager.details()
        else:
            print("exiting")
            exit()
if __name__=="__main__":
    main()

        

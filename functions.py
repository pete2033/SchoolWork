from tkinter import *
from tkinter import ttk

import sqlite3 as sql

connection=sql.connect("database.db")
cursor=connection.cursor()

table=('''CREATE TABLE IF NOT EXISTS RoomDB(
roomNum INT NOT NULL,
Booked BOOLEAN NOT NULL,
BookerName TEXT NOT NULL,
RoomType TEXT NOT NULL
)
''')

cursor.execute(table)


class Room(object):
    NoOfRooms=50
    roomList=[(1,"",0,30,False, "premium"),(2,"",0,30,False,"standard"),(50, "", 0, 30, False, "standard")]
    #list format = ( roomNum,  Name,  NumberOfPeople,  RoomCost,   RoomBooked,  RoomType)
    #roomNum, RoomCost never need to be changed for that room
    #roomType also will not change for the room number
    def __init__(self):
        pass

    def BookRoom():
        BookingName = BookingNameEntry.get()
        numberOfPeople=BookingNumEntry.get()
        #typeEntry=BookingTypeEntry.get()
        type="standard"
        room=SearchFor(type)

        if SearchFor(type)=="none":
            room=createRoom(type)
        print(room)
        #room[1]=BookingName
        #room[2]=numberOfPeople
        print(room[3])
        print(room)


    def CancelBooking(self, Name):
        self.RoomBooked=False
        self.Name=""
        self.NumberOfPeople=0

    def SaveChanges(self):
        print("")


window =Tk()
window.title("Hotel Management")
window.geometry("500x500")
#setting up the window
#neccessary

MainMenuFrame=Frame(window)
MainMenuFrame.grid(column=0, row=0, padx=5, pady=5)
#for grid.forget() to work properly these have to be .grid on a seperate line
BookingFrame=Frame(window)
BookingFrame.grid(column=0, row=0, padx=5, pady=5)
labelBkngMnu=Label(BookingFrame, text="Room Booking").grid(row=0, column=0)
BookingNameEntry=StringVar()
BookingNumEntry=IntVar()
BookingTypeEntry={1:"Standard",2:"Premium"}
BKNGname=Entry(BookingFrame, width=20, textvariable=BookingNameEntry).grid(row=1, column=0)
BKNGnum=Entry(BookingFrame, width=20, textvariable=BookingNumEntry).grid(row=1, column=1)
BKNGtypeStandard=Radiobutton(BookingFrame, text="Standard", variable=BookingTypeEntry, value=1).grid(row=2, column=0)
BKNGtypePremium=Radiobutton(BookingFrame, text="Premium",variable=BookingTypeEntry, value=2).grid(row=2, column=1)
BKNGmakeButton=Button(BookingFrame, width=20, text="Submit Details", command=lambda:Room.BookRoom()).grid(row=3, column=0)

BookingFrame.grid_forget()
#menus other than main menu should also be hidden immediately
#as to only display the main menu,
#can be placed in the same space

AvailRoomFrame=Frame(window)
AvailRoomFrame.grid(column=0, row=0, padx=5, pady=5)
labelAvailRooms=Label(AvailRoomFrame, text="Rooms currently available are").grid(row=0, column=0)
AvailRoomFrame.grid_forget()

def BookingMenu():
    print("Booking Button pressed")
    BookingFrame.grid()
    MainMenuFrame.grid_forget()

def AvailRoomMenu():
    print("Avail Room Button pressed")
    AvailRoomFrame.grid()
    MainMenuFrame.grid_forget()

def ShowMainMenu():
    AvailRoomFrame.grid_forget()
    BookingFrame.grid_forget()
    MainMenuFrame.grid()
    print("Main Menu Button pressed")

BookingButton=Button(MainMenuFrame, text="Book", width=30, height=10,command=lambda:BookingMenu()).grid(row=0, column=0)
spacer1=(ttk.Separator(MainMenuFrame, orient="horizontal").grid(row=0, column=1))
AvailRoomButton=(Button(MainMenuFrame, text="See Available Rooms", width=30, height=10,command=lambda:AvailRoomMenu()).grid(row=0, column=2))

MainMenuButtonBKNGMNU=Button(BookingFrame, text="MainMenu", width=30, height=5, command=lambda:ShowMainMenu())
MainMenuButtonBKNGMNU.grid(row=4, column=0)

MainMenuButtonAVLRMS=Button(AvailRoomFrame, text="MainMenu", width=30, height=5, command=lambda:ShowMainMenu())
MainMenuButtonAVLRMS.grid(row=4, column=0)


def createRoom(type):
    searchlist=Room.roomList
    currentHighest=searchlist[0][0]
    counter=0
    while counter<len(searchlist):
        if searchlist[counter][0]>currentHighest:
            previousHighest=currentHighest
            currentHighest=searchlist[counter][0]
        counter+=1
#if all 50 rooms are booked, cannot book a new room
#will return an error statement to say no more
    if currentHighest==50:
        if previousHighest==50:
            print("No more rooms available")
            return
        else:
            currentHighest=previousHighest+1
#if room number is even, room type is standard
#if room number if odd, room type is premium
#different room types will have different costs
    if currentHighest%2==0:
        #even
        roomType="standard"
        cost=30
    else:
        #odd
        roomType="premium"
        cost=50

    toAppend = (currentHighest, "", 0, cost, False, roomType)
    #print("adding",toAppend)
    #Room.roomList.append(toAppend)
    Room.roomList.sort()

    if roomType==type:
        return Room.roomList
        #save changes
    else:
        createRoom(type)

def SearchFor(type):
    searchlist=Room.roomList
    currentHighest=searchlist[0][0]
    counter=0
    #if even, standard
    #if odd, premium
    while counter<len(searchlist):
        currentHighest = searchlist[counter][0]
        if currentHighest%2==0:
        #even
            roomType="standard"
        else:
        #odd
            roomType="premium"
        if roomType==type:
            if searchlist[counter][4]==False:
                return searchlist[counter]
        else:
            counter+=1
    return "none"


#createRoom("standard")
#createRoom("premium")
#print(SearchFor("standard"))
#window.mainloop()

roomNum=1
Booked=True
Booker="J. Smith"
Roomtype="standard"
cursor=connection.execute("INSERT INTO roomDB VALUES ((?),(?),(?),(?))",[roomNum,Booked,Booker,Roomtype])
roomNum=2
Booked=False
Booker=""
Roomtype="premium"
cursor=connection.execute("INSERT INTO roomDB VALUES ((?),(?),(?),(?))",[roomNum,Booked,Booker,Roomtype])
cursor = connection.execute("SELECT * FROM roomDB")
#for row in cursor:
    #print(row)

cursor = connection.execute("SELECT * FROM roomDB")
for row in cursor:
    if row[3]=="standard":
        print(row)
from tkinter import *
from tkinter import ttk
import sqlite3 as sql
import dearpygui.dearpygui as dpg

connection=sql.connect("database.db")
cursor=connection.cursor()

table=('''CREATE TABLE IF NOT EXISTS RoomDB(
roomNum INT NOT NULL,
Booked BOOLEAN NOT NULL,
BookerName TEXT NOT NULL,
RoomType TEXT NOT NULL
)
''')
#room type can be used to find cost, so row for price not needed

cursor.execute(table)

dpg.create_context()
dpg.create_viewport()
dpg.setup_dearpygui()

with dpg.window(label="Example Window", tag="main"):

    with dpg.child_window(label="Example Window", tag="bookings"):
        dpg.add_text("bookings")
        dpg.add_button(label="book", callback=lambda:dpg.configure_item("bookings", show=False))

    with dpg.child_window(label="Available Rooms", tag="available"):
        dpg.add_text("Available Rooms")

dpg.show_viewport()
dpg.configure_item("main", height=350, width=500)
dpg.start_dearpygui()
dpg.destroy_context()

class Room(object):
    NoOfRooms=50
    #needed to compare DB against as to not create an infinite no. of rooms.
    #can be easily changed to accomodate diff. numbers, but set to 50 for testing for now.
    def __init__(self):
        pass

    def BookRoom(self):
        BookingName = BookingNameEntry.get()
        numberOfPeople=BookingNumEntry.get()
        typeEntry=typeRadioVar.get()
        print(BookingName)
        print(numberOfPeople)
        print(typeEntry)

    def CancelBooking(self, Name):
        BookingName=""
        numberOfPeople=0
        Booked=False
        connection.execute("UPDATE roomDB SET Booked=FALSE WHERE roomNum=?",())


    def SaveChanges(self):
        connection.commit()



window=Tk()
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
BKNGname=Entry(BookingFrame, width=20, textvariable=BookingNameEntry).grid(row=1, column=0)
BKNGnum=Entry(BookingFrame, width=20, textvariable=BookingNumEntry).grid(row=1, column=1)

typeRadioVar=StringVar()
BKNGtypeStandard=Radiobutton(BookingFrame, text="Standard", variable=typeRadioVar, value="standard").grid(row=2, column=0)
BKNGtypePremium=Radiobutton(BookingFrame, text="Premium",variable=typeRadioVar, value="premium").grid(row=2, column=1)

BKNGmakeButton=Button(BookingFrame, width=20, text="Submit Details", command=lambda:Room.BookRoom(Room)).grid(row=3, column=0)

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


#def createRoom(type):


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




# roomNum=1
# Booked=True
# Booker="J. Smith"
# Roomtype="standard"
# cursor=connection.execute("INSERT INTO roomDB VALUES ((?),(?),(?),(?))",[roomNum,Booked,Booker,Roomtype])
# roomNum=2
# Booked=False
# Booker=""
# Roomtype="premium"
# cursor=connection.execute("INSERT INTO roomDB VALUES ((?),(?),(?),(?))",[roomNum,Booked,Booker,Roomtype])
# cursor = connection.execute("SELECT * FROM roomDB")
# #for row in cursor:
#     #print(row)
#
# cursor = connection.execute("SELECT * FROM roomDB")
# for row in cursor:
#     if row[3]=="standard":
#         print(row)
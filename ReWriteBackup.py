from tkinter import *
from tkinter import ttk
import sqlite3 as sql
import dearpygui.dearpygui as dpg
import re
import requests
import unittest
import logging

connection=sql.connect("HotelDataBase.db",check_same_thread=False)
cursor=connection.cursor()
table=('''CREATE TABLE IF NOT EXISTS roomDB(
roomNum INT NOT NULL,
Booked BOOLEAN NOT NULL,
BookerName TEXT NOT NULL,
BookerContact INT NOT NULL,
RoomType TEXT NOT NULL
)
''')
#room types are single, double or suite
#room type can be used to find cost, so row for price not needed
cursor.execute(table)

log=logging.getLogger(__name__)
logging.basicConfig(filename="LogEntry.log",level=logging.DEBUG, format="%(asctime)s-%(levelname)s-%(lineno)d-%(message)s")
log.info("program started")

def RemoveSymbolsFromTheList(toFix):
    toFix = str(toFix)
    cleaned = re.sub(r'[^a-zA-Z0-9\s:]', '', toFix)
    return cleaned


dpg.create_context()
dpg.create_viewport()
dpg.setup_dearpygui()

roomNum=1
Booked=True
Booker="J. Smith"
BookerContact="01234567890"
Roomtype="single"
cursor=connection.execute("INSERT INTO roomDB VALUES ((?),(?),(?),(?),(?))",[roomNum,Booked,Booker,BookerContact,Roomtype])
roomNum=2
Booked=False
Booker=""
BookerContact=""
Roomtype="double"
cursor=connection.execute("INSERT INTO roomDB VALUES ((?),(?),(?),(?),(?))",[roomNum,Booked,Booker,BookerContact,Roomtype])
roomNum=3
Booked=True
Booker="S. Wells"
BookerContact="00987654321"
Roomtype="suite"
cursor=connection.execute("INSERT INTO roomDB VALUES ((?),(?),(?),(?),(?))",[roomNum,Booked,Booker,BookerContact,Roomtype])


#this cannot be OOP as they don't work together.
def getRoomData(sender, app_data, user_data):
    print(user_data)
    log.debug("in the 'getRoomData' function")
    Room.bookRoom(RMcls, user_data)


class userInterface(object):
    def __init__(self):
        pass

    def showMainMenu(self):
        dpg.configure_item("available", show=False)
        dpg.configure_item("bookings", show=False)
        dpg.configure_item("cancel", show=False)
        dpg.configure_item("mainmenu", show=True)

    def showAvailableRooms(self):
        dpg.configure_item("available", show=True)
        dpg.configure_item("bookings", show=False)
        dpg.configure_item("cancel", show=False)
        dpg.configure_item("mainmenu", show=False)

    def showBook(self, room):
        log.debug("showBook")
        dpg.configure_item("detailswindow",show=True)
        dpg.configure_item("detailsroomtext",default_value=room)


UIcls=userInterface()

class Room(object):
    NoOfRooms=50
    #needed to compare DB against as to not create an infinite no. of rooms.
    #can be easily changed to accomodate diff. numbers, but set to 50 for testing for now.
    def __init__(self):
        pass

    def bookRoom(self, room):
        log.debug("bookRoom")
        userInterface.showBook(UIcls, room)
        return room
        dpg.configure_item("detailswindow",show=False)

    def MakeBooking(self):
        roomNum,roomName,roomContact=EditRoom(self)



    def CancelBooking(self, Name):
        BookingName=""
        numberOfPeople=0
        Booked=False
        connection.execute("UPDATE roomDB SET Booked=FALSE WHERE roomNum=?",())


    def SaveChanges(self):
        connection.commit()

    def showAvailable(self):
        list=[]
        cursor = connection.execute("SELECT * FROM roomDB")
        for row in cursor:
            currentRoom=int(row[0])
            print(currentRoom)
            with dpg.child_window(height=90,width=465):
                #app_data=0
                #user_data=row[0]
                dpg.add_button(label=(RemoveSymbolsFromTheList(("Room",row[0],"Type:",row[4]))), callback=getRoomData,user_data=row[0],width=450, height=74)

    def EditRoom(self):
        print("AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA")
        log.debug("EditRoom")
        roomNum=dpg.get_value("detailsroomtext")
        bookingName=dpg.get_value("bookingpageName")
        bookingNumber=dpg.get_value("bookingpageNumber")
        log.debug(("room number:",roomNum))
        log.debug(("bookingName:",bookingName))
        log.debug(("bookingNumber:",str(bookingNumber)))
        cursor=connection.execute("UPDATE roomDB SET Booked=True WHERE roomNum=?",(roomNum))
        cursor = connection.execute("UPDATE roomDB SET BookerName=(?) WHERE roomNum=?",[bookingName,roomNum])
        cursor = connection.execute("UPDATE roomDB SET BookerContact=(?) WHERE roomNum=?", [bookingNumber, roomNum])
        cursor=connection.execute("SELECT * FROM roomDB WHERE roomNum=?",(roomNum))
        for row in cursor:
            log.debug(("room has been changed to",row))
        Room.SaveChanges(self)
        return roomNum,bookingName,bookingNumber


RMcls=Room()

with dpg.window(label="Hotel Management System", tag="mainwindow"):

    with dpg.child_window(label="Main Menu", tag="mainmenu"):
        dpg.add_text("Main Menu")
        dpg.add_button(label="View Available Rooms", tag="viewavailable", callback=lambda:userInterface.showAvailableRooms(UIcls))

    with dpg.child_window(label="Book Room", tag="bookings",show=False):
        dpg.add_text("bookings")
        dpg.add_button(label="back", callback=lambda:dpg.configure_item("bookings", show=False))

    with dpg.child_window(label="Available Rooms", tag="available", show=False):
        dpg.add_text("Available Rooms")
        dpg.add_text(Room.showAvailable(RMcls))
        dpg.add_button(label="Main Menu", callback=lambda:userInterface.showMainMenu(UIcls))

    with dpg.child_window(label="Cancel Booking", tag="cancel", show=False):
        dpg.add_text("Cancel Bookings")
        dpg.add_button(label="Main Menu", callback=lambda:userInterface.showMainMenu(UIcls))

    with dpg.child_window(label="Confirm Details", tag="bookingdetails", show=False):
        dpg.add_text("Confirm Details")


with dpg.window(label="Booking Details", tag="detailswindow", show=False):
    dpg.add_text("Booking Details")
    dpg.add_text(tag="detailsroomtext",default_value="")
    dpg.add_input_text(tag="bookingpageName",hint="Enter Booking Name", width=400)
    dpg.add_input_text(tag="bookingpageNumber",hint="Enter Contact Number", width=400)
    dpg.add_button(label="Make Booking", callback=lambda:Room.EditRoom(RMcls), width=200)



dpg.show_viewport()
dpg.configure_item("mainwindow", height=400, width=700)
dpg.start_dearpygui()
dpg.destroy_context()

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


def getConversion(wanted):
    response=requests.get("https://api.frankfurter.dev/v2/rates?base=gbp")
    responseAsJSON=response.json()
#print(responseAsJSON)
#print(responseAsJSON[0]["date"])
#print(responseAsJSON[0]["quote"])
    responseCode = response.status_code
    try:
        if responseCode != 200:
            raise Exception("something went wrong with response")
        count=0
        for i in responseAsJSON:
            if responseAsJSON[count]["quote"]==wanted:
                return(i["rate"])
            count=count+1
    except:
        print("something went wrong with response")


def newAmount(cost,currency):
    rate=getConversion(currency)
    amount=rate*cost
    return amount

def roomDetails(roomNumber):
    roomNumber=int(roomNumber)
    cursor=connection.execute("SELECT RoomType FROM roomDB WHERE roomNum=(?)",[roomNumber])
    for row in cursor:
        roomType=row[0]

    roomTypes={"single":30,"double":40,"suite":50}
    roomCost=roomTypes[roomType]
    return roomCost, roomType


# roomCost,roomType=roomDetails(1)
# print("room cost is",roomCost)
# print("room type is",roomType)
# roomCost,roomType=roomDetails(2)
# print("room cost is",roomCost)
# print("room type is",roomType)
# roomCost,roomType=roomDetails(3)
# print("room cost is",roomCost)
# print("room type is",roomType)
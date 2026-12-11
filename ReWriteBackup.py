from ast import increment_lineno
from tkinter import *
from tkinter import ttk
import sqlite3 as sql
import dearpygui.dearpygui as dpg
import re
import requests
import unittest
import logging
import datetime as dt
from datetime import date
from datetime import datetime
from datetime import timedelta


connection=sql.connect("HotelDataBase.db",check_same_thread=False)
cursor=connection.cursor()
table=('''CREATE TABLE IF NOT EXISTS roomDB(
roomNum INT NOT NULL,
Booked BOOLEAN NOT NULL,
BookerName TEXT NOT NULL,
BookerContact INT NOT NULL,
RoomType TEXT NOT NULL,
checkInDate DATETIME NOT NULL,
checkOutDate DATETIME NOT NULL
)
''')
#cursor.execute("DROP TABLE IF EXISTS roomDB")
cursor.execute(table)
#room types are single, double or suite
#room type can be used to find cost, so row for price not needed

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

def populate():
    log.debug("populate")
    roomNum=1
    Booked=True
    Booker="J. Smith"
    BookerContact="01234567890"
    Roomtype="single"
    checkin=dt.date.today()
    duration=3
    checkout=checkin+timedelta(duration)
    cursor=connection.execute("INSERT INTO roomDB VALUES ((?),(?),(?),(?),(?),(?),(?))",[roomNum,Booked,Booker,BookerContact,Roomtype,checkin,checkout])
    roomNum=2
    Booked=False
    Booker=""
    BookerContact=""
    Roomtype="double"
    checkin=dt.date.today()
    checkout=checkin+timedelta(duration)
    cursor=connection.execute("INSERT INTO roomDB VALUES ((?),(?),(?),(?),(?),(?),(?))",[roomNum,Booked,Booker,BookerContact,Roomtype,checkin,checkout])
    roomNum=3
    Booked=True
    Booker="S. Wells"
    BookerContact="00987654321"
    Roomtype="suite"
    checkin=dt.date(year=2026, month=11, day=14)
    duration=2
    checkout=checkin+timedelta(duration)
    cursor=connection.execute("INSERT INTO roomDB VALUES ((?),(?),(?),(?),(?),(?),(?))",[roomNum,Booked,Booker,BookerContact,Roomtype,checkin,checkout])
    Room.SaveChanges(RMcls)

#this cannot be OOP as they don't work together.
def getRoomData(sender, app_data, user_data):
    userInterface.clearAvailableRooms(UIcls)
    print(user_data)
    log.debug("in the 'getRoomData' function")
    Room.bookRoom(RMcls, user_data)


class userInterface(object):
    def __init__(self):
        pass

    def showMainMenu(self):
        userInterface.clearAvailableRooms(UIcls)
        dpg.configure_item("available", show=False)
        dpg.configure_item("bookings", show=False)
        dpg.configure_item("cancel", show=False)
        dpg.configure_item("mainmenu", show=True)
        dpg.configure_item("detailswindow", show=False)

    def showAvailableRooms(self):
        dpg.configure_item("available", show=True)
        dpg.configure_item("bookings", show=False)
        dpg.configure_item("cancel", show=False)
        dpg.configure_item("mainmenu", show=False)
        Room.showAvailable(RMcls)

    def clearAvailableRooms(self):
        cursor=connection.execute("SELECT roomNum FROM roomDB")
        numbers=cursor.fetchall()
        print("all of them are",numbers)
        print("Len of numbers ", len(numbers))
        i=0
        dpg.delete_item("availableHolder")
        while i < len(numbers):
            dpg.delete_item(str(i+1))
            i=i+1
        #dpg.delete_item("availableErrorHolder")

    def showCancelMenu(self):
        dpg.set_value("cancelName", value="")
        dpg.set_value("cancelNumber", value="")
        dpg.configure_item("available", show=False)
        dpg.configure_item("bookings", show=False)
        dpg.configure_item("cancel", show=True)
        dpg.configure_item("mainmenu", show=False)

    def showBook(self, room):
        log.debug("showBook")
        dpg.configure_item("detailswindow",show=True)
        dpg.configure_item("detailsroomtext",default_value=room)

    def getSelectedDate(self):
        picked_date = dpg.get_value("availableDatePicker")
        log.debug(("picked date:", picked_date))
        pickedYear = picked_date['year']
        pickedYear=pickedYear+1900
        pickedMonth = picked_date['month']
        pickedMonth=pickedMonth+1
        pickedDay = picked_date['month_day']
        date=dt.date(year=pickedYear, month=pickedMonth, day=pickedDay)
        return date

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
        dpg.configure_item("detailswindow",show=True)
        dpg.configure_item("available",show=False)
        return room

    def CancelRoom(self):
        name=dpg.get_value("cancelName")
        contact=int(dpg.get_value("cancelNumber"))
        log.debug(("name for cancelling:",name))
        log.debug(("contact for cancelling:",contact))
        try:
            cursor=connection.execute("SELECT COUNT(*) FROM roomDB WHERE BookerName=(?) AND BookerContact=(?)",(name,contact))
            exists=cursor.fetchone()[0]
            if exists==0:
                with dpg.window(tag="cancelPopup", show=True, no_title_bar=True, modal=True, no_move=True):
                    dpg.add_text("Could not find the booking, try again")
                    dpg.add_button(label="OK", callback=lambda:dpg.delete_item("cancelPopup"), width=50, height=50)
                log.info("Booking could not be found")
            cursor=connection.execute("SELECT * FROM roomDB WHERE BookerName=(?) AND BookerContact=(?)",(name,contact))
            for row in cursor:
                log.debug(("selected row:",row))
            Room.CancelBooking(RMcls, row[0])
        except:
            cursor = connection.execute("SELECT * FROM roomDB WHERE BookerName=(?) AND BookerContact=(?)",(name, contact))
            for row in cursor:
                log.debug(("rows after error:", row))
            log.warning("CancelRoom failed")

    def MakeBooking(self):
        roomNum,roomName,roomContact=EditRoom(self)

    def CancelBooking(self, roomNum):
        connection.execute("UPDATE roomDB SET Booked=FALSE, BookerName='', BookerContact='' WHERE roomNum=(?)",[roomNum])
        log.info(("room",roomNum,"cancelled"))
        Room.SaveChanges(RMcls)
        cursor = connection.execute("SELECT * FROM roomDB WHERE roomNum=(?)",[roomNum])
        check=cursor.fetchone()
        log.debug(check)

    def SaveChanges(self):
        connection.commit()
        log.info(" DB changes saved")


    def showAvailable(self):
        cursor=connection.execute("SELECT COUNT(*) FROM roomDB")
        availCount=cursor.fetchone()[0]
        cursor = connection.execute("SELECT * FROM roomDB")
        log.debug("In the showAvailable function")
        try:
            availableholderwindow=dpg.add_child_window(parent="available",tag="availableHolder",height=300,width=465, border=False, before="availPageMainMenuButton")
            for row in cursor:
                log.debug(("availCount is",availCount))
                currentRoom=int(row[0])
                log.debug(("currently looking at",currentRoom))
                if row[1]==False:
                    dpg.add_button(parent="availableHolder",tag=(RemoveSymbolsFromTheList(row[0])),label=(RemoveSymbolsFromTheList(("Room",row[0],"Type:",row[4]))), callback=getRoomData,user_data=row[0],width=450, height=74)
                else:
                    availCount=availCount-1
                    log.debug(("availCount after:",availCount))
                if availCount==0:
                    raise Exception
        except:
            #with dpg.child_window(parent="available",tag="availableErrorHolder",height=90,width=465, border=False, before="availPageMainMenuButton"):
            dpg.add_text(parent="availableHolder",tag="notAvailErrorMSG",default_value="No rooms currently available")
            log.debug("failed to create button")


    def EditRoom(self):
        log.debug("EditRoom")
        roomNum=dpg.get_value("detailsroomtext")
        bookingName=dpg.get_value("bookingpageName")
        bookingNumber=dpg.get_value("bookingpageNumber")
        checkin=userInterface.getSelectedDate(UIcls)
        duration=dpg.get_value("bookingpageDuration")
        checkout=checkin+timedelta(days=duration)
        log.debug(("room number:",roomNum))
        log.debug(("bookingName:",bookingName))
        log.debug(("bookingNumber:",str(bookingNumber)))
        cursor=connection.execute("UPDATE roomDB SET Booked=True WHERE roomNum=?",(roomNum))
        cursor = connection.execute("UPDATE roomDB SET BookerName=(?) WHERE roomNum=?",[bookingName,roomNum])
        cursor = connection.execute("UPDATE roomDB SET BookerContact=(?) WHERE roomNum=?", [bookingNumber, roomNum])
        cursor=connection.execute("UPDATE roomDB SET checkInDate=(?) WHERE roomNum=?",[checkin, roomNum])
        cursor=connection.execute("UPDATE roomDB SET checkOutDate=(?) WHERE roomNum=?",[checkout, roomNum])
        cursor=connection.execute("SELECT * FROM roomDB WHERE roomNum=?",(roomNum))
        for row in cursor:
            log.debug(("room has been changed to",row))
        #Room.SaveChanges(self)
        userInterface.showMainMenu(UIcls)
        Room.SaveChanges(RMcls)
        return roomNum,bookingName,bookingNumber


RMcls=Room()

with dpg.window(label="Hotel Management System", tag="mainwindow"):

    with dpg.child_window(label="Main Menu", tag="mainmenu"):
        dpg.add_text("Main Menu")
        dpg.add_button(label="View Available Rooms", tag="viewavailable", callback=lambda:userInterface.showAvailableRooms(UIcls), width=667, height=160)
        dpg.add_button(label="Cancel Booking", tag="cancelbutton",callback=lambda:userInterface.showCancelMenu(UIcls), width=667, height=160)

    with dpg.child_window(label="Book Room", tag="bookings",show=False):
        dpg.add_text("bookings")
        dpg.add_button(label="back", callback=lambda:dpg.configure_item("bookings", show=False))

    with dpg.child_window(label="Available Rooms", tag="available", show=False):
        dpg.add_text("Available Rooms")
        dpg.add_button(tag="availPageMainMenuButton",label="Main Menu", callback=lambda:userInterface.showMainMenu(UIcls))

    with dpg.child_window(label="Booking Details", tag="detailswindow", show=False):
        dpg.add_text("Booking Details")
        dpg.add_text(tag="detailsroomtext", default_value="")
        dpg.add_input_text(tag="bookingpageName", hint="Enter Booking Name", width=400)
        dpg.add_input_text(tag="bookingpageNumber", hint="Enter Contact Number", width=400, decimal=True)
        dpg.add_text("Please select a date")
        dpg.add_date_picker(tag="availableDatePicker", default_value={'month_day':11, 'month':11, 'year':126}, callback=lambda:userInterface.getSelectedDate(UIcls))
        dpg.add_input_int(tag="bookingpageDuration",min_value=1, max_value=364, max_clamped=True, width=400)
        dpg.add_button(label="Make Booking", callback=lambda: Room.EditRoom(RMcls), width=200)

    with dpg.child_window(label="Cancel Booking", tag="cancel", show=False):
        dpg.add_text("Cancel Bookings")
        dpg.add_input_text(tag="cancelName", hint="Search for Booking Name", width=400)
        dpg.add_input_text(tag="cancelNumber", hint="Search for Contact Number", width=400, decimal=True)
        dpg.add_button(label="Cancel Booking",callback=lambda: Room.CancelRoom(RMcls), width=200)
        dpg.add_button(label="Main Menu", callback=lambda:userInterface.showMainMenu(UIcls))

# Room.SaveChanges(RMcls)


#populate()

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


Room.SaveChanges(RMcls)
cursor=connection.execute("SELECT * FROM roomDB")
for row in cursor:
    print(row)


# print(RemoveSymbolsFromTheList(dt.date.today()))
# inputdate="20261211"
# inputdate=list(inputdate)
# dateyear=inputdate[0:4]
# datemonth=inputdate[4:6]
# dateday=inputdate[6:8]
# print(RemoveSymbolsFromTheList(dateyear))
# print(RemoveSymbolsFromTheList(datemonth))
# print(RemoveSymbolsFromTheList(dateday))
#
#
# end=dt.date(2026,12,15)
# start=date.today()
# time_to=abs(end-start)
# print(time_to.days)
# dateinaweek = date.today() + timedelta(days=7)
# #print(dateinaweek)
# dpg_date=dpg.get_value("##date_picker")
# #print(dpg_date)
# date=datetime(year=dpg_date['year'] + 1900, month=dpg_date['month'] +1, day=dpg_date['month_day'])
# #print(date)
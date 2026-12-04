import logging
#import coloredlogs




log=logging.getLogger()
log.setLevel(logging.DEBUG)
#logging.basicConfig(level="DEBUG")
#log=logging.getLogger("AccuWeather")
logging.basicConfig( filename="entry.log", level=logging.DEBUG, format="%(asctime)s-%(levelname)s-%(message)s")
#logging.basicConfig(level="DEBUG")
log.debug("no harm info")
log.info("Hello, world")

def add(x,y):
    log=logging.getLogger()
    log.info("Add function is working")
    print(x+y)

def sub(x,y):
    log=logging.getLogger()
    log.warning("X should always be greater than Y")
    print(x-y)

def mul(x,y):
    log=logging.getLogger()
    log.debug("Multiplication of a and b")
    print(x*y)

def div(x,y):
    log=logging.getLogger()
    log.error("cannot divide x over y")
    print(x/y)

def divTwo(x,y):
    if y==0:
        log=logging.getLogger()
        log.error("Y must not be zero")
    else:
        log.info("Div funciton is otherwise working")
        print(x/y)


add(1,2)
sub(2,1)
mul(2,2)
div(3,1)
divTwo(3,0)


#log=logging.getLogger(__name__)
#coloredlogs.install(level="DEBUG", logger=log)

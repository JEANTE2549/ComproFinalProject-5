import csv
import datetime

def report():
    with open('adminReport.csv','r') as Rfile:
        csv_reader = csv.reader(Rfile)
        for row in csv_reader:
            for i in row:
                print(f'There\'re {i} report.')

def addPage():
    flightID = int(input('Enter ID: '))
    origin = input('Enter origin: ')
    destination = input('Enter destination')
    departure = input('Departure date (DD-MM-YYYY): ')
    input_format = "%d-%m-%Y"
    departureDay = datetime.datetime.strptime(departure, input_format).date()
    price = int(input('Enter price of ticket: '))

    flightData = [[flightID, origin, destination, departureDay,price]]
    with open('flights.csv','a',newline='') as Afile:
        csv_append = csv.writer(Afile)
        csv_append.writerows(flightData)

def readTicket():
    print('read ticket.')
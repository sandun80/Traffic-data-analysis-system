# Task D: Histogram Display
import csv
from datetime import datetime
import math
from collections import Counter
import tkinter as tk

#histogram class
class HistogramApp:

    def __init__(self, traffic_data, date):
        self.traffic_data = traffic_data
        self.canvas_width = 1300
        self.canvas_height = 720
        self.date = date
        self.root = tk.Tk()
        self.canvas = tk.Canvas(self.root, width=self.canvas_width, height=self.canvas_height, bg="lightgrey")
        self.canvas.pack()
        Fdate = datetime.strptime(self.date,"%d%m%Y").strftime("%d/%m/%Y")
        self.label = tk.Label(self.root, text=f"Histogram of Vehicle Frequency per Hour ({Fdate})",font=('Arial', 12))
        self.canvas.create_window(200, 60, window=self.label)

        self.hours_lbl = tk.Label(self.root, text="Hours 00:00 to 24:00", font=("Arial", 10))
        self.canvas.create_window(self.canvas_width / 2, self.canvas_height - 20, window=self.hours_lbl)

        self.getVehicles()
        self.draw_histogram()
        self.add_legend()
        self.setup_window()
        self.run()

    def getVehicles(self):
        with open(f"traffic_data{self.date}.csv", "r") as file:
            reader = csv.DictReader(file)

            for line in reader:
                hour = datetime.strptime(line['timeOfDay'], '%H:%M:%S').time().hour
                formatted_hour = f"{hour:02}"

                if line['JunctionName'] == 'Elm Avenue/Rabbit Road':
                    self.traffic_data[formatted_hour][0] += 1

                if line['JunctionName'] == 'Hanley Highway/Westway':
                    self.traffic_data[formatted_hour][1] += 1



    def setup_window(self):
        self.root.geometry('1300x720+100+50')
        self.root.title("Histogram")
        self.root.resizable(False, False)

    def draw_histogram(self):
        max_val = max([max(val) for val in self.traffic_data.values()])

        g_width = self.canvas_width // len(self.traffic_data)
        bar_width = g_width // 3
        scale_fact = 0.7
        scale = int((self.canvas_height * scale_fact) // max_val)

        for i, (label, (value1, value2)) in enumerate(self.traffic_data.items()):
            g_start = i * g_width
            x0_1 = g_start + 10
            x1_1 = x0_1 + bar_width
            x0_2 = x1_1 + 2
            x1_2 = x0_2 + bar_width

            y0_1 = self.canvas_height - (value1 * scale) - 50
            y1_1 = self.canvas_height - 50

            y0_2 = self.canvas_height - (value2 * scale) - 50
            y1_2 = self.canvas_height - 50

            self.canvas.create_rectangle(x0_1, y0_1, x1_1, y1_1, fill="lightgreen")
            self.canvas.create_text(
                x0_1 + bar_width / 2, y0_1 - 10, text=str(value1), fill="green"
            )
            self.canvas.create_rectangle(x0_2, y0_2, x1_2, y1_2, fill="lightpink")
            self.canvas.create_text(
                x0_2 + bar_width / 2, y0_2 - 10, text=str(value2), fill="deeppink"
            )

            label_x = (x0_1 + x1_2) / 2
            label_y = self.canvas_height - 40
            self.canvas.create_text(label_x, label_y, text=label, fill="black")

    def add_legend(self):
        self.canvas.create_rectangle(10, 90, 40, 120, fill='lightgreen')
        self.canvas.create_rectangle(10, 130, 40, 160, fill='lightpink')
        self.canvas.pack()
        self.elmlbl = tk.Label(self.root, text="Elm Avenue/Rabbit Road", font=("Arial", 10))
        self.canvas.create_window(120, 106, window=self.elmlbl)
        self.hanlylbl = tk.Label(self.root, text="Hanley Highway/Westway", font=("Arial", 10))
        self.canvas.create_window(120, 145, window=self.hanlylbl)
        self.canvas.pack()

    def run(self):
        self.root.mainloop()


# Task E: Code Loops to Handle Multiple CSV Files
class MultiCSVProcessor:
    def __init__(self, current_data):

        self.current_data = current_data

    def load_csv_file(self,File_Path,date):
        
        try:
            datafile = open(File_Path, "r")

        except:
            print("File Not Found")
            self.process_files()

        else:
            outcomes = process_csv_data(datafile)
            datafile.close()
            HistogramApp(self.current_data, date)
            save_results_to_file(outcomes)
            self.process_files()
        

    def clear_previous_data(self):

        for key in self.current_data:
            self.current_data[key] = [0, 0]

    def handle_user_interaction(self):
        
        date = validate_date_input()
        filePath = f"traffic_data{date}.csv"
        self.load_csv_file(filePath,date)


    def process_files(self):
        
        self.clear_previous_data()
        validate_continue_input()


traffic_data = {
    "00": [0, 0], "01": [0, 0], "02": [0, 0], "03": [0, 0], "04": [0, 0],
    "05": [0, 0], "06": [0, 0], "07": [0, 0], "08": [0, 0], "09": [0, 0],
    "10": [0, 0], "11": [0, 0], "12": [0, 0], "13": [0, 0], "14": [0, 0],
    "15": [0, 0], "16": [0, 0], "17": [0, 0], "18": [0, 0], "19": [0, 0],
    "20": [0, 0], "21": [0, 0], "22": [0, 0], "23": [0, 0]
}


def validate_date_input():
    checklist = []
    thirtyMonths = [4, 6, 9, 11]

    while True:
        if len(checklist) == 0:
            try:
                day = int(input("Please enter the day of the survey in the format dd: "))
                if day > 31 or day < 1:
                    print("Out of range - values must be in the range 1 and 31")
                    continue
            except ValueError:
                print("Day should be an integer")
                continue
            else:
                checklist.append(day)

        if len(checklist) == 1:
            try:
                month = int(input("Please enter the month of the survey in the format MM: "))
                if month > 12 or month < 1:
                    print("Out of range - values must be in the range 1 to 12")
                    continue
            except ValueError:
                print("Month should be an integer")
                continue
            else:
                if month == 2 and day > 29:
                    print("There is a problem with the day entered...")
                    checklist.clear()
                    continue
                elif month in thirtyMonths and day > 30:
                    print("The month you entered cannot have more than 30 days...")
                    checklist.clear()
                    continue
                else:
                    checklist.append(month)

        if len(checklist) == 2:
            try:
                year = int(input("Please enter the year of the survey in the format YYYY: "))
                if year > 2024 or year < 2000:
                    print("Out of range - values must range from 2000 and 2024")
                    continue
            except ValueError:
                print("Year should be an integer")
                continue
            else:
                checklist.clear()
                if year % 4 != 0:
                    if day > 28 and month == 2:
                        print("The year you entered is not a leap year")
                    else:
                        date = datetime(year, month, day)
                        Valdate = date.strftime("%d%m%Y")
                        return Valdate
                else:
                    date = datetime(year, month, day)
                    Valdate = date.strftime("%d%m%Y")
                    return Valdate


def display_outcomes(outcomes):
    print(outcomes)


def process_csv_data(fileName):
    Vehiclecount = 0
    Truckscount = 0
    Electriccount = 0
    Twowheelcount = 0
    Elmbuscount = 0
    hourarr = []
    speedcount = 0
    elmcount = 0
    hancount = 0
    elmvehicle = 0
    scooter = 0
    inandout = 0
    raincount = 0
    bicyclecount = 0
    tothour = 0
    outarray = []
    rainarr = []
    peakhrs = []

    reader = csv.DictReader(fileName)

    for line in reader:
        if line['VehicleType']:
            Vehiclecount += 1

        if line['VehicleType'] == "Truck":
            Truckscount += 1

        if line['elctricHybrid'] == 'True':
            Electriccount += 1

        if line['VehicleType'] == 'Motorcycle' or line['VehicleType'] == 'Bicycle' or line['VehicleType'] == 'Scooter':
            Twowheelcount += 1

        if line['JunctionName'] == 'Elm Avenue/Rabbit Road' and line['VehicleType'] == 'Buss' and line[
            'travel_Direction_out'] == 'N':
            Elmbuscount += 1

        if line['travel_Direction_in'] == line['travel_Direction_out']:
            inandout += 1

        if line['VehicleType'] == 'Bicycle':
            bicyclecount += 1

        if int(line['VehicleSpeed']) > int(line['JunctionSpeedLimit']):
            speedcount += 1

        if line['JunctionName'] == 'Hanley Highway/Westway':
            hancount += 1

        if line['VehicleType'] == 'Scooter' and line['JunctionName'] == 'Elm Avenue/Rabbit Road':
            scooter += 1

        if line['JunctionName'] == 'Elm Avenue/Rabbit Road':
            elmvehicle += 1

        if line['JunctionName'] == 'Hanley Highway/Westway':
            peaktime = datetime.strptime(line['timeOfDay'], '%H:%M:%S').time()
            peakhour = peaktime.hour
            peakhrs.append(peakhour)

        if line['Weather_Conditions'] == 'Light Rain' or line['Weather_Conditions'] == 'Heavy Rain':
            Rtime = datetime.strptime(line['timeOfDay'], '%H:%M:%S').time()
            Rhour = Rtime.hour
            if Rhour not in rainarr:
                raincount += 1
                rainarr.append(Rhour)

    count = Counter(peakhrs)
    maxpeak = max(count.values())
    peakhrString = ""
    Peakhrarr = [x for x in count if count[x] == maxpeak]

    for item in Peakhrarr:
        peakhrString += f"{item}:00 and {int(item) + 1}:00, "

    outcome = f"""
    Data file selected is {fileName.name}.
    The total number of vehicles recorded for this date is {Vehiclecount}.
    The total number of trucks recorded for this date is {Truckscount}.
    The total number of electric vehicles for this date is {Electriccount}.
    The total number of two-wheeled vehicles for this date is {Twowheelcount}.
    The total number of busses leaving Elm Avenue/Rabbit Road heading north is {Elmbuscount}.
    The total number of vehicles through both junctions not turning left or right is {inandout}.
    The percentage of total vehicles recorded that are trucks for this date is {round((Truckscount / Vehiclecount) * 100)}%.
    The average number of bike per hour for this date is {round(bicyclecount / 24)}.
    The total number of vehicles recorded as over the speed limit for this date is {speedcount}.
    The total number of vehicles recorded through Elm  Avenue/Rabbit road junction is {elmvehicle}.
    The total number of vehicles recorded through Hanley Highway/Westway is {hancount}.
    {math.trunc((scooter / elmvehicle) * 100)}% of vehicles recorded through Elm Avenue/rabbit Road are scooters.
    The highest number of vehicles in an hour on Hanley Highway/Westway is {maxpeak}.
    The most vehicles through Hanley Highway/Westway were recorded between {peakhrString}.
    The number of hours of rain for this date is {raincount}.
    """
    display_outcomes(outcome)
    return outcome


def validate_continue_input():
    response = input("Enter Y if you want to check another date or press N to exit: ").upper()

    if response == 'Y':
        MainObj.handle_user_interaction()

    elif response == 'N':
        print("Exited the survey...")

    else:
        print("Invalid input")
        validate_continue_input()



def save_results_to_file(outcomes, file_name="results.txt"):
    file = open(file_name, "a")
    file.write(outcomes + "\n******************************************************")
    file.flush()
    file.close()

'''
def main():
    try:
        date = validate_date_input()
        datafile = open(f"traffic_data{date}.csv", "r")

    except:
        print("File Not Found")
        validate_continue_input()

    else:
        outcomes = process_csv_data(datafile)
        HistogramApp(traffic_data, date)
        save_results_to_file(outcomes)
        MultiCSVProcessor(traffic_data)
        datafile.close()
'''

MainObj = MultiCSVProcessor(traffic_data)
MainObj.handle_user_interaction()
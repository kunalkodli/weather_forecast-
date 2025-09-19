from tkinter import *
import requests
import json
import datetime
from PIL import ImageTk, Image

root=Tk()
root.title("Weather App")
root.geometry("380x460")
root['background'] = "white"

#Logo Image
new = ImageTk.PhotoImage(Image.open('logo.jpeg'))
Label(root, image=new).pack()

# Date and Time
dt = datetime.datetime.now()
Label(root, text=dt.strftime('%A--'), bg='white', font=("bold", 15)).pack()
Label(root, text=dt.strftime('%m %B'), bg='white', font=("bold", 15)).pack()
Label(root, text=dt.strftime('%I : %M %p'),bg='white', font=("bold", 15)).pack()



def get_weather_report(api_key,city):
    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"
    response = requests.get(url)
    data = json.loads(response.text)

    if data["cod"] != "404":
        current_temperature = data["main"]["temp"]
        humidity = data["main"]["humidity"]
        tempmin = data["main"]['temp_min']
        tempmax = data["main"]['temp_max']
        longtitude = data["coord"], ['lon']
        latitude = data['coord'], ['lat']
        country = data['sys']['country']
        citi = data['name']

        top = Toplevel()
        top.title("Report")
        root.iconify()
        Label(top, text="Country").grid(row=1, column=0)
        Label(top, text=country).grid(row=1, column=1)
        Label(top, text="City").grid(row=2, column=0)
        Label(top, text=citi).grid(row=2, column=1)
        Label(top, text="Current Temperature").grid(row=3, column=0)
        Label(top,text=current_temperature).grid(row=3,column=1)
        Label(top, text="Humidity").grid(row=4, column=0)
        Label(top,text=humidity).grid(row=4,column=1)
        Label(top, text="Today maximum temperature").grid(row=5, column=0)
        Label(top,text=tempmax).grid(row=5,column=1)
        Label(top, text="Today minimum temperature").grid(row=6, column=0)
        Label(top,text=tempmin).grid(row=6,column=1)
        Button(top,text="OKAY",command=lambda :back(top)).grid()

    else:
        print("City not found. Please check the city name and try again.")

def back(top):
    top.destroy()
    root.update()
    root.deiconify()

city_entry=StringVar()
Entry(root,textvariable=city_entry).pack()
Button(root, text="Search", command=lambda :get_weather_report('66873f24895efa824bf2f011602b4ae6',(city_entry.get()))).pack()

root.mainloop()

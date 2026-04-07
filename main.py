from pyscript import display, document 
import numpy as np
import matplotlib.pyplot as plt


def sample_numpy(e):
    document.getElementById('OutputGraph').innerHTML = " " #To avoid duplicate graphs when the button is clicked


    cookies = np.array(['Mon', 'Tues', 'Wed', 'Thurs', 'Fri', 'Sat', 'Sun']) #For the x-axis showcasing the week days
    sold_cookies = np.array([5, 1, 4, 3, 6, 7, 2]) #For the y-axis showcasing how many boxes of cookies were sold on the week days.
    cookies_graph = plt.plot(cookies, sold_cookies) #For the graph using the data based on the arrays based on the week days and the number of boxes sold.
    plt.show(cookies_graph) #To show the graph
    plt.title("Boxes of Cookies Sold") #For the title of the graph to be displayed at the top
    plt.xlabel("Week Days") #The label for the x-axis being "Week Days"
    plt.ylabel("Boxes of Cookies") #The label for the y-axis being "Boxes of Cookies"
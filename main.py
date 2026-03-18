"""
Name: Mason Conaway
Date: 3/17/2026
Class: CYOP 300
"""
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

def main():
    """Allows the user to navigate the menu"""
    print("\n********** Welcome to the Python Data Analysis App **********")
    # continuously checks the answer until a valid one is detected
    while True:
        print("\n\tSelect the file you want to analyze: ")
        print("\t\t1.  Population Data")
        print("\t\t2.  Housing Data")
        print("\t\t3.  Exit")
        choice = input("\n\t\tEnter your choice: ")
        match choice:
            case '1':
                show_population_menu()
            case '2':
                show_housing_menu()
            case '3':
                thank_user()
                return
            case _:
                print("Please enter a valid choice")

def show_population_menu():
    """Shows the menu for population data"""
    print("\n********** Population Data Menu **********")

    # saves the data from the analysis in its own lists to read
    ids, geography, tg_ids, tg_ids2, apr_pop, july_pop, change_pop = analyze_population_data()
    print("\tSelect the column you want to analyze: ")
    print("\t\ta. Population on April 1")
    print("\t\tb. Population on July 1")
    print("\t\tc. Change in Population")
    print("\t\td. Exit")

    choice = input("\n\t\tEnter your choice: ")

    match choice:
        case 'a':
            plot_hist(apr_pop, 'April Population')
            get_data_statistics(apr_pop)
            return
        case 'b':
            plot_hist(july_pop, 'July Population')
            get_data_statistics(july_pop)
            return
        case 'c':
            plot_hist(change_pop, 'Change in Population')
            get_data_statistics(change_pop)
            return
        case 'd':
            thank_user()
            return
        case _:
            print("Please enter a valid choice")

def show_housing_menu():
    """Shows the menu for housing data"""
    print("\n********** Housing Data Menu **********")

    # saves the data from the analysis in its own lists to read
    ages, bedrooms, built, units, rooms, weight, utility = analyze_housing_data()
    while True:
        print("\tSelect the column you want to analyze: ")
        print("\t\ta. Age of Owner")
        print("\t\tb. Number of Bedrooms")
        print("\t\tc. Year Built")
        print("\t\td. Total number of rooms")
        print("\t\te. Utility Costs")
        print("\t\tf. Exit")

        choice = input("\n\t\tEnter your choice: ")

        # get the input from the user and match it to a string
        match choice.lower():
            case 'a':
                plot_hist(ages, 'Age')
                get_data_statistics(ages)
                return
            case 'b':
                plot_hist(bedrooms, "Number of Bedrooms")
                get_data_statistics(bedrooms)
                return
            case 'c':
                plot_hist(built, "Year Built")
                get_data_statistics(built)
                return
            case 'd':
                plot_hist(rooms, "Number of Rooms")
                get_data_statistics(rooms)
                return
            case 'e':
                plot_hist(utility, "Utility Costs")
                get_data_statistics(utility)
                return
            case 'f':
                return
            case _:
                print("Please enter a valid choice")

def analyze_population_data():
    """Analyzes the population data"""
    try:
        # read the csv and pull each of the columns into its own list
        population_file = pd.read_csv("PopChange.csv")
        ids = population_file["Id"]
        geography = population_file["Geography"]
        target_geo_ids = population_file["Target Geo Id"]
        target_geo_ids2 = population_file["Target Geo Id2"]
        apr_pop = population_file["Pop Apr 1"]
        july_pop = population_file["Pop Jul 1"]
        change_pop = population_file["Change Pop"]
        # return the list for the other functions to use
        return ids, geography, target_geo_ids, target_geo_ids2, apr_pop, july_pop, change_pop
    except FileNotFoundError:
        print("Files not found")
        return None

def analyze_housing_data():
    """Analyzes the housing data"""
    try:
        # read the csv and pull each of the columns into its own list
        housing_file = pd.read_csv("Housing.csv")
        ages = housing_file["AGE"]
        bedrooms = housing_file["BEDRMS"]
        built = housing_file["BUILT"]
        units = housing_file["NUNITS"]
        rooms = housing_file["ROOMS"]
        weight = housing_file["WEIGHT"]
        utility = housing_file["UTILITY"]
        # return the list for the other functions to use
        return ages, bedrooms, built, units, rooms, weight, utility
    except FileNotFoundError:
        print("Files not found")
        return None

def get_data_statistics(data):
    """Gets statistics about the data"""
    count = len(data) # length of the data list
    mean = np.mean(data) # numpy mean of the data
    median = np.median(data) # numpy median of the data
    std = np.std(data) # numpy standard deviation of the data
    minimum = np.min(data) # numpy min of the data
    maximum = np.max(data) # numpy max of the data
    print("\n\t\t\tCount = " + str(count))
    print("\t\t\tMean = " + str(mean))
    print("\t\t\tMedian = " + str(median))
    print("\t\t\tStandard Deviation = " + str(std))
    print("\t\t\tMinimum = " + str(minimum))
    print("\t\t\tMaximum = " + str(maximum))

def plot_hist(data, title):
    """Plots the histogram of the data"""
    plt.hist(data, bins=30, color='skyblue', edgecolor='black')
    plt.title(title)
    plt.show()

def thank_user():
    """Thanks the user"""
    print("\n*****************************************")
    print("     Thank you for using the program")
    print("*****************************************")

main()

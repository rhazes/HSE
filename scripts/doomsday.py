import sys


def month_doomsday(m, y):
    """enter a month from 1-12 and return
    the days of the month that are Doomsday"""

    # this code will have to use your is_leap_year code
    # to determine the Doomsdays for Jan and Feb
    pass


def century_day(y):
    """enter a year and return the day,
    of the Century's Doomsday as
    a string. Eg. Monday"""
    pass


def year_doomsday(y):
    """return the day of the week for the Doomsday
    of the year, y"""
    pass


def doomsday(m, d, y):
    # enter your code and return the string that corresponds to the
    # day of the week for the month(m), day(d), year(y)
    pass


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("usage: python doomsday.py mm/dd/yyyy")

    # this will parse the date that you call the script with
    # into integer values for month, day and year
    month, day, year = list(map(int, sys.argv[1].split("/")))

    print(f"{month}/{day}/{year} was a {doomsday(month, day, year)}")

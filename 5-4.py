import random
import datetime
from array import array


def generate_random_dates(num_dates: int = 10, years_back: int = 5):

    end_date = datetime.date.today()

    start_date = end_date - datetime.timedelta(days=years_back * 365)

    dates = []
    for _ in range(num_dates):
        total_days = (end_date - start_date).days
        random_days = random.randint(0, total_days)
        random_date = start_date + datetime.timedelta(days=random_days)
        dates.append(random_date)
    return dates

def main():

    dates = generate_random_dates(10, 5)
    date_strings = []
    for date in dates:
        date_strings.append(date.strftime("%Y-%m-%d"))
    differences = []
    for i in range(len(dates) - 1):
        delta = dates[i + 1] - dates[i]
        diff_days = abs(delta.days)
        differences.append(diff_days)
    diff_array = array('I', differences)
    for i in range(len(dates) - 1):
        print(f"Разница между {date_strings[i]} и {date_strings[i + 1]}: {diff_array[i]} дней")
if __name__ == "__main__":
    main()
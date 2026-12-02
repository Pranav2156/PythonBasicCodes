import csv

with open('placement.csv', newline='') as csvfile:
    data = csv.reader(csvfile, delimiter=',')

    for row in data:
        print(','.join(row))

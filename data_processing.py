import csv, os

__location__ = os.path.realpath(
    os.path.join(os.getcwd(), os.path.dirname(__file__)))

cities = []
with open(os.path.join(__location__, 'Cities.csv')) as f:
    rows = csv.DictReader(f)
    for r in rows:
        cities.append(dict(r))

# Print first 5 cities only
for city in cities[:5]:
    print(city)

# Print the average temperature of all the cities
print("The average temperature of all the cities:")
temps = []
for city in cities:
    temps.append(float(city['temperature']))
print(sum(temps)/len(temps))
print()

# Print the average temperature of all the cities
print("The average temperature of all the cities:")
temps = [float(city['temperature']) for city in cities]
print(sum(temps)/len(temps))
print()

# Print all cities in Germany
print("All cities in Germany:")
city_list = []
for city in cities:
    if city['country'] == 'Germany':
        city_list.append(city['city'])
print(city_list)
print()

# Print all cities in Spain with a temperature above 12°C
print("All cities in Spain with a temperature above 12°C:")
city_list = []
for city in cities:
    if float(city['temperature']) >= 12 and city['country'] == 'Spain':
        city_list.append(city['city'])
print(city_list)
print()

# Count the number of unique countries
print("The number of unique countries:")
city_list = []
for city in cities:
    if city['country'] not in city_list:
        city_list.append(city['country'])
print(len(city_list))
print()

# Print the average temperature for all the cities in Germany
print("The average temperature for all the cities in Germany:")
city_list = []
for city in cities:
    if city['country'] == 'Germany':
        city_list.append(float(city['temperature']))
print(sum(city_list)/len(city_list))
print()

# Print the max temperature for all the cities in Italy
print("The max temperature for all the cities in Italy:")
city_list = []
for city in cities:
    if city['country'] == 'Italy':
        city_list.append(float(city['temperature']))
print(max(city_list))
print()

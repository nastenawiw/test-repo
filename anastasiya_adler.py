import random 

parking_lot_2=[
    ['HON', 'HYU', None, 'TES', 'TOY', None, 'NIS', 'FORD', 'HON', 'TES'],
    ['TOY', None, 'FORD', 'HON', 'NIS', None, 'TES', None, 'TOY', 'HYU'],
    ['NIS', 'TES', 'TOY', 'HYU', None, 'FORD', 'HON', None, 'HYU', 'TOY'],
    ['FORD', 'HON', None, 'NIS', 'TES', 'TOY', None, 'HYU', 'FORD', None],
    ['TES', None, 'HON', 'FORD', 'NIS', None, 'TOY', 'TES', 'HON', 'HYU'],
    ['TOY', 'NIS', None, None, 'FORD', 'HYU', 'HON', 'TES', 'TOY', None],
    ['HYU', None, 'FORD', 'TES', 'HON', 'NIS', 'TOY', None, 'TES', 'HON'],
    ['HON', 'FORD', 'TES', None, 'HYU', 'NIS', None, 'TOY', 'HON', 'FORD']
]

car_mark = ["TOY", "BMW" , "TES", "KIA" , "HYU"]


print('hello')
def create_parking(rows=6, cols=5):
    parking = []
    for r in range(rows):
        row = []
        for c in range(cols):
            if random.random() < 0.7: 
                car = random.choice(car_mark)
                row.append(car)
            else:
                row.append(None)
        parking.append(row)
    return parking

def print_parking(parking):
    for row in parking:
        for cell in row:
            print(cell, end='\t')
        print()

def count_cars(parking , car_name):
    car_name_count = []
    for row in parking:
        count = row.count(car_name)
        car_name_count.append(count)
    return car_name_count

def odd_row(parking, empty_park=None):
    empty_counts = []
    for row in parking:
        row_index = parking.index(row)
        if row_index % 2 != 0:
            count_none = row.count(empty_park)
            empty_counts.append((row_index, count_none))
    return empty_counts

def top_brands(parking):
    cars_groups = { "TOY":0, "BMW":0, "TES":0, "KIA":0, "HYU":0 }
    
    for row in parking:
        for park in row:
            if park is not None:
                if park in cars_groups:
                    cars_groups[park] +=1
                else:
                    cars_groups["HYU"] +=1

    for b, n in sorted(cars_groups.items(), key=lambda x:x[1], reverse=True)[:3]:
        print(f"{b}: {n}")

def only_both_parks(parking, parking_lot_2):
    set1 = set()
    for row in parking:
        for car in row:
            if car is not None:
                set1.add(car)
    
    set2 = set()
    for row in parking_lot_2:
        for car in row:
            if car is not None:
                set2.add(car)
    
    union_set = set1.union(set2)
    intersection_set = set1.intersection(set2)
    only_first = union_set - intersection_set
    
    print("Only in first parking lot:", only_first)
    print("Union of both parking lots:", union_set)

def main():
    parking = create_parking()
    print("The parking looks like:")
    print_parking(parking)

    print("The list of TES in each row:")
    print(count_cars(parking, car_name="TES"))

    print("The number of empty parks in odd rows:")
    print(odd_row(parking, empty_park=None))

    print("Top 3 brands in the Parking Lot:")
    top_brands(parking)

    print(" Only in first parking lot and union:")
    only_both_parks(parking, parking_lot_2)

main()

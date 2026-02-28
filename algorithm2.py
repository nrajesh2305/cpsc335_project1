"""
Name: Nithin Rajesh
Course: CPSC 335 - Spring 2026
Project 1 - Algorithm 2
"""

def preferred_starting_city(city_distances, fuel, mpg):

    """

    city_distances: List of distances between cities
    fuel: List of fuel available at each city
    mpg: Miles per gallon

    returns: Index of preferred starting city

    """

    total_fuel = 0
    current_fuel = 0
    start_city = 0

    # Go through all cities once.
    for i in range(len(city_distances)):
        # Conversion between gallons of fuel to miles.
        fuel_available = fuel[i] * mpg

        # distance to next city
        distance = city_distances[i]

        # Update the total and current fuel balances
        total_fuel += fuel_available - distance
        current_fuel += fuel_available - distance

        # If we ever run out of fuel, current start cannot work
        if current_fuel < 0:
            # Go to the next city
            start_city = i + 1

            # Reset the current fuel balance.
            current_fuel = 0
        
    return start_city

if __name__ == "__main__":
    city_distances = [5, 25, 15, 10, 15]
    fuel = [1, 2, 1, 0, 3]
    mpg = 10

    print("Preferred Starting City: ", preferred_starting_city(city_distances, fuel, mpg))
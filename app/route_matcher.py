
def find_buses_by_destination(routes, destination):

    # Convert destination to lowercase
    destination = destination.strip().lower()

    matching_buses = []

    # Check every bus
    for route in routes:

        direction = route["running_towards"].lower()

        # Check whether destination exists in bus direction
        if destination in direction:

            matching_buses.append(route)

    return matching_buses

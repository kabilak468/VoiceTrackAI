
from app.way2cbe import fetch_bus_routes
from app.route_matcher import find_buses_by_destination


url = "https://way2cbe.com/buses-from-cms%20%20%20ganapathy-to-kct%20%20%20saravanampatti"


# Fetch buses from Way2CBE
routes = fetch_bus_routes(url)


# Get destination from user
destination = input("Enter your destination: ")


# Find matching buses
matching_buses = find_buses_by_destination(
    routes,
    destination
)


# Display results
print("\n========== VOICETRACK AI ==========")

if matching_buses:

    print("Matching buses found:\n")

    for bus in matching_buses:

        print("Bus Number:", bus["bus_number"])
        print("Running Towards:", bus["running_towards"])
        print("-----------------------------")

else:

    print("No matching buses found.")

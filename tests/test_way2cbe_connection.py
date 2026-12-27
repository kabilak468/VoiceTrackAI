
from app.way2cbe import fetch_bus_routes


url = "https://way2cbe.com/buses-from-cms%20%20%20ganapathy-to-kct%20%20%20saravanampatti"


try:

    routes = fetch_bus_routes(url)

    print("\n========== VOICETRACK AI ==========")
    print("Way2CBE Route Extraction Successful!")

    print("\n========== BUS ROUTES ==========")

    for route in routes:

        print("Bus Number:", route["bus_number"])
        print("Running Towards:", route["running_towards"])
        print("-----------------------------")

    print("\nTotal buses found:", len(routes))


except Exception as error:

    print("Error:", error)

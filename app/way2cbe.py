
import requests
from bs4 import BeautifulSoup


def fetch_bus_routes(url):

    headers = {
        "User-Agent": "VoiceTrackAI/1.0 (educational project)"
    }

    # Step 1: Retrieve webpage
    response = requests.get(
        url,
        headers=headers,
        timeout=15
    )

    response.raise_for_status()

    # Step 2: Parse HTML
    soup = BeautifulSoup(response.text, "html.parser")

    # Step 3: Find the route table
    tables = soup.find_all("table")

    if not tables:
        raise ValueError("No route table found on webpage")

    # Step 4: Extract table headers
    for table in tables:

        rows = table.find_all("tr")

        if not rows:
            continue

        headers_row = rows[0]

        column_names = [
            cell.get_text(" ", strip=True).lower()
            for cell in headers_row.find_all(["th", "td"])
        ]

        if "bus no" not in column_names:
            continue

        if "running towards" not in column_names:
            continue

        bus_index = column_names.index("bus no")
        direction_index = column_names.index("running towards")

        # Step 5: Extract bus information
        bus_routes = []

        for row in rows[1:]:

            cells = row.find_all(["td", "th"])

            if len(cells) <= max(bus_index, direction_index):
                continue

            bus_number = cells[bus_index].get_text(
                " ", strip=True
            )

            running_towards = cells[direction_index].get_text(
                " ", strip=True
            )

            if bus_number and running_towards:

                bus_routes.append({
                    "bus_number": bus_number,
                    "running_towards": running_towards
                })

        return bus_routes

    raise ValueError("Expected bus route columns were not found")

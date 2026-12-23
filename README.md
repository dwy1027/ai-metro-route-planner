# ai-metro-route-planner

Python coursework that plans routes on a Lyon metro graph with uninformed and informed search.

## English summary

This repository contains a metro route planner. Stations are graph nodes; travel times come from the city data files. Depth-first search, breadth-first search, uniform-cost search, and A* are implemented. Uniform-cost search and A* can optimize for fewest stops, travel time, distance, or number of line transfers. A helper maps a city coordinate to the nearest station or stations.

The code is recovered Universitat Autònoma de Barcelona Artificial Intelligence coursework and still includes the original scaffolding (`SubwayMap.py`, `utils.py`, `TestCases.py`, and `CityInformation/`). There is no graphical interface.

## What it does

- Loads station coordinates, line speeds, and a travel-time matrix.
- Expands neighbouring stations and drops cyclic paths.
- Searches with DFS, BFS, uniform-cost search, and A*.
- For uniform-cost search and A*, `type_preference` selects the cost:
  - `0`: number of stops
  - `1`: travel time
  - `2`: distance (`time * line speed`; transfers cost 0)
  - `3`: number of line transfers
- Finds the closest station IDs to a coordinate, and can run A* from those stations.

## Tech

- Python 3
- NumPy (used when reading the cost tables)

## How to run

From the repository root:

```bash
python3 -m pip install -r requirements.txt
cd Code
python3 TestCases.py
```

The tests load `CityInformation/Lyon_smallCity/`. They cover expansion, cycle removal, DFS, BFS, cost and heuristic functions, uniform-cost search, A*, nearest-station lookup, and A* from coordinates.

Example search from Python, still from `Code/`:

```python
import os
from SearchAlgorithm import uniform_cost_search, Astar
from utils import read_station_information, read_cost_table, read_information

root = "../CityInformation/Lyon_smallCity/"
metro = read_station_information(os.path.join(root, "Stations.txt"))
metro.add_connection(read_cost_table(os.path.join(root, "Time.txt")))
metro.add_velocity(read_information(os.path.join(root, "InfoVelocity.txt")))

print(uniform_cost_search(9, 3, metro, type_preference=1).route)
print(Astar(8, 1, metro, type_preference=0).route)
```

`CityInformation/Lyon_bigCity/` is included as additional course data. The unit tests use the small city only.

## Status

Implemented: map loading, DFS, BFS, uniform-cost search, A*, nearest-station lookup, and the unit tests in `Code/TestCases.py`.

Unfinished: there is no command-line or graphical front end, and the larger city is not covered by automated tests.

## Provenance

UAB Artificial Intelligence coursework, including instructor-supplied scaffolding and city data. Original student identifiers were removed from the source files.

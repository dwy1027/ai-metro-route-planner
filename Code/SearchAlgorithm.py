# This file contains all the required routines to make an A* search algorithm.
#
__authors__ = "REDACTED"
__group__ = "REDACTED"
# _________________________________________________________________________________________
# Intel.ligencia Artificial
# Curs 2022 - 2023
# Universitat Autonoma de Barcelona
# _______________________________________________________________________________________

from SubwayMap import *
from utils import *
import os
import math
import copy
from copy import deepcopy

def expand(path, map):
    """
     It expands a SINGLE station and returns the list of class Path.
     Format of the parameter is:
        Args:
            path (object of Path class): Specific path to be expanded
            map (object of Map class):: All the information needed to expand the node
        Returns:
            path_list (list): List of paths that are connected to the given path.
    """
     # print("path: ", path.route)
     # print("map Size: ", map.__sizeof__())

    newPath = Path(path.route)
    aux = deepcopy(newPath)
    listPath = []
    for i in map.connections:
        if path.last == i:
            # print("Key Values: ", map.connections[i])
            for z in map.connections[i]:
                # print("NewPath: ", z)
                newPath.add_route(z)
                listPath.append(deepcopy(newPath))
                newPath = deepcopy(aux)
    return list(listPath)


def remove_cycles(path_list):
    """
     It removes from path_list the set of paths that include some cycles in their path.
     Format of the parameter is:
        Args:
            path_list (LIST of Path Class): Expanded paths
        Returns:
            path_list (list): Expanded paths without cycles.
    """
    path_listCopy = deepcopy(path_list)

    for i in path_list:
        pathN = deepcopy(i)
        iterator1 = 0
        iterator2 = len(pathN.route)
        if iterator1 == iterator2:
            break
        for itExtern in range(iterator1, iterator2):
            for it in range(itExtern + 1, iterator2):
                if pathN.route[itExtern] == pathN.route[it]:
                    path_listCopy.remove(pathN)

    return path_listCopy


def insert_depth_first_search(expand_paths, list_of_path):
    """
     expand_paths is inserted to the list_of_path according to DEPTH FIRST SEARCH algorithm
     Format of the parameter is:
        Args:
            expand_paths (LIST of Path Class): Expanded paths
            list_of_path (LIST of Path Class): The paths to be visited
        Returns:
            list_of_path (LIST of Path Class): List of Paths where Expanded Path is inserted
    """
    if list_of_path is not None:
        return expand_paths + list_of_path
    return expand_paths


def depth_first_search(origin_id, destination_id, map):
    """
     Depth First Search algorithm
     Format of the parameter is:
        Args:
            origin_id (int): Starting station id
            destination_id (int): Final station id
            map (object of Map class): All the map information
        Returns:
            list_of_path[0] (Path Class): the route that goes from origin_id to destination_id
    """
    NodeArel = Path(origin_id)
    list = [NodeArel]
    if list[0].last == destination_id:
        return list

    while list[0].last != destination_id or list is None:
        pathExpand = deepcopy(expand(list[0], map))
        head, *tail = deepcopy(list)
        pathRemoved = deepcopy(remove_cycles(pathExpand))
        list = deepcopy(insert_depth_first_search(pathRemoved, tail))
        if list[0].last == destination_id:
            return list[0]
    return None
    


def insert_breadth_first_search(expand_paths, list_of_path):
    """
        expand_paths is inserted to the list_of_path according to BREADTH FIRST SEARCH algorithm
        Format of the parameter is:
           Args:
               expand_paths (LIST of Path Class): Expanded paths
               list_of_path (LIST of Path Class): The paths to be visited
           Returns:
               list_of_path (LIST of Path Class): List of Paths where Expanded Path is inserted
    """
    if list_of_path is not None:
        return list_of_path + expand_paths
    return expand_paths


def breadth_first_search(origin_id, destination_id, map):
    """
     Breadth First Search algorithm
     Format of the parameter is:
        Args:
            origin_id (int): Starting station id
            destination_id (int): Final station id
            map (object of Map class): All the map information
        Returns:
            list_of_path[0] (Path Class): The route that goes from origin_id to destination_id
    """
    NodeArel = Path(origin_id)
    list = [NodeArel]
    if list[0].last == destination_id:
        return list

    while list[0].last != destination_id or list is None:
        pathExpand = deepcopy(expand(list[0], map))
        head, *tail = deepcopy(list)
        pathRemoved = deepcopy(remove_cycles(pathExpand))
        list = deepcopy(insert_breadth_first_search(pathRemoved, tail))
        if list[0].last == destination_id:
            return list[0]
    return None


def _edge_cost(path, map, type_preference):
    """Return the cost of the last hop of path for the chosen preference."""
    previous_id = path.penultimate
    current_id = path.last
    travel_time = map.connections[previous_id][current_id]
    previous_line = map.stations[previous_id]['line']
    current_line = map.stations[current_id]['line']
    same_line = previous_line == current_line

    if type_preference == 0:
        return 1
    if type_preference == 1:
        return travel_time
    if type_preference == 2:
        if not same_line:
            return 0
        return travel_time * map.stations[previous_id]['velocity']
    if type_preference == 3:
        return 0 if same_line else 1
    raise ValueError("Unknown type_preference: {}".format(type_preference))


def calculate_cost(expand_paths, map, type_preference=0):
    """
         Calculate the cost according to type preference
         Format of the parameter is:
            Args:
                expand_paths (LIST of Paths Class): Expanded paths
                map (object of Map class): All the map information
                type_preference: INTEGER Value to indicate the preference selected:
                                0 - Adjacency
                                1 - minimum Time
                                2 - minimum Distance
                                3 - minimum Transfers
            Returns:
                expand_paths (LIST of Paths): Expanded path with updated cost
    """
    for path in expand_paths:
        total = 0
        for index in range(1, len(path.route)):
            hop = Path(path.route[:index + 1])
            total += _edge_cost(hop, map, type_preference)
        path.g = total
    return expand_paths


def insert_cost(expand_paths, list_of_path):
    """
        expand_paths is inserted to the list_of_path according to COST VALUE
        Format of the parameter is:
           Args:
               expand_paths (LIST of Path Class): Expanded paths
               list_of_path (LIST of Path Class): The paths to be visited
           Returns:
               list_of_path (LIST of Path Class): List of Paths where expanded_path is inserted according to cost
    """
    if list_of_path is None:
        list_of_path = []
    combined = list(list_of_path) + list(expand_paths)
    combined.sort(key=lambda path: path.g)
    return combined


def uniform_cost_search(origin_id, destination_id, map, type_preference=0):
    """
     Uniform Cost Search algorithm
     Format of the parameter is:
        Args:
            origin_id (int): Starting station id
            destination_id (int): Final station id
            map (object of Map class): All the map information
            type_preference: INTEGER Value to indicate the preference selected:
                            0 - Adjacency
                            1 - minimum Time
                            2 - minimum Distance
                            3 - minimum Transfers
        Returns:
            list_of_path[0] (Path Class): The route that goes from origin_id to destination_id
    """
    frontier = [Path(origin_id)]
    if origin_id == destination_id:
        return frontier[0]

    while frontier:
        current = frontier[0]
        if current.last == destination_id:
            return current
        expanded = remove_cycles(expand(current, map))
        expanded = calculate_cost(expanded, map, type_preference)
        frontier = insert_cost(expanded, frontier[1:])
    return None


def calculate_heuristics(expand_paths, map, destination_id, type_preference=0):
    """
     Calculate and UPDATE the heuristics of a path according to type preference
     WARNING: In calculate_cost, we didn't update the cost of the path inside the function
              for the reasons which will be clear when you code Astar (HINT: check remove_redundant_paths() function).
     Format of the parameter is:
        Args:
            expand_paths (LIST of Path Class): Expanded paths
            map (object of Map class): All the map information
            destination_id (int): Final station id
            type_preference: INTEGER Value to indicate the preference selected:
                            0 - Adjacency
                            1 - minimum Time
                            2 - minimum Distance
                            3 - minimum Transfers
        Returns:
            expand_paths (LIST of Path Class): Expanded paths with updated heuristics
    """
    destination = map.stations[destination_id]
    destination_coord = [destination['x'], destination['y']]
    max_velocity = max(map.velocity.values()) if map.velocity else 1

    for path in expand_paths:
        station = map.stations[path.last]
        station_coord = [station['x'], station['y']]
        distance = euclidean_dist(station_coord, destination_coord)

        if type_preference == 0:
            heuristic = 0 if path.last == destination_id else 1
        elif type_preference == 1:
            heuristic = distance / max_velocity
        elif type_preference == 2:
            heuristic = distance
        elif type_preference == 3:
            if path.last == destination_id or station['line'] == destination['line']:
                heuristic = 0
            else:
                heuristic = 1
        else:
            raise ValueError("Unknown type_preference: {}".format(type_preference))
        path.update_h(heuristic)
    return expand_paths


def update_f(expand_paths):
    """
      Update the f of a path
      Format of the parameter is:
         Args:
             expand_paths (LIST of Path Class): Expanded paths
         Returns:
             expand_paths (LIST of Path Class): Expanded paths with updated costs
    """
    for path in expand_paths:
        path.update_f()
    return expand_paths


def remove_redundant_paths(expand_paths, list_of_path, visited_stations_cost):
    """
      It removes the Redundant Paths. They are not optimal solution!
      If a station is visited and have a lower g-cost at this moment, we should remove this path.
      Format of the parameter is:
         Args:
             expand_paths (LIST of Path Class): Expanded paths
             list_of_path (LIST of Path Class): All the paths to be expanded
             visited_stations_cost (dict): All visited stations cost
         Returns:
             new_paths (LIST of Path Class): Expanded paths without redundant paths
             list_of_path (LIST of Path Class): list_of_path without redundant paths
             visited_stations_cost (dict): Updated visited stations cost
    """
    visited = dict(visited_stations_cost) if visited_stations_cost is not None else {}
    new_paths = []

    for path in expand_paths:
        station_id = path.last
        if station_id not in visited or path.g < visited[station_id]:
            visited[station_id] = path.g
            new_paths.append(path)

    filtered_list = []
    for path in list_of_path:
        station_id = path.last
        if station_id not in visited or path.g <= visited[station_id]:
            filtered_list.append(path)

    return new_paths, filtered_list, visited


def insert_cost_f(expand_paths, list_of_path):
    """
        expand_paths is inserted to the list_of_path according to f VALUE
        Format of the parameter is:
           Args:
               expand_paths (LIST of Path Class): Expanded paths
               list_of_path (LIST of Path Class): The paths to be visited
           Returns:
               list_of_path (LIST of Path Class): List of Paths where expanded_path is inserted according to f
    """
    if list_of_path is None:
        list_of_path = []
    combined = list(list_of_path) + list(expand_paths)
    combined.sort(key=lambda path: path.f)
    return combined


def coord2station(coord, map):
    """
        From coordinates, it searches the closest stations.
        Format of the parameter is:
        Args:
            coord (list):  Two REAL values, which refer to the coordinates of a point in the city.
            map (object of Map class): All the map information
        Returns:
            possible_origins (list): List of the Indexes of stations, which corresponds to the closest station
    """
    distant = []
    coordStation = []
    for ID_Stations in map.stations:
        coordStation = [map.stations[ID_Stations]['x'], map.stations[ID_Stations]['y']]
        distant.append(euclidean_dist(coord, coordStation))

    index = [i + 1 for i, x in enumerate(distant) if x == min(distant)]
    return index


def Astar(origin_id, destination_id, map, type_preference=0):
    """
     A* Search algorithm
     Format of the parameter is:
        Args:
            origin_id (int): Starting station id
            destination_id (int): Final station id
            map (object of Map class): All the map information
            type_preference: INTEGER Value to indicate the preference selected:
                            0 - Adjacency
                            1 - minimum Time
                            2 - minimum Distance
                            3 - minimum Transfers
        Returns:
            list_of_path[0] (Path Class): The route that goes from origin_id to destination_id
    """
    origin_path = Path(origin_id)
    calculate_heuristics([origin_path], map, destination_id, type_preference)
    update_f([origin_path])
    frontier = [origin_path]
    visited_stations_cost = {origin_id: 0}

    while frontier:
        current = frontier[0]
        if current.last == destination_id:
            return current
        expanded = remove_cycles(expand(current, map))
        expanded = calculate_cost(expanded, map, type_preference)
        expanded, remaining, visited_stations_cost = remove_redundant_paths(
            expanded, frontier[1:], visited_stations_cost
        )
        expanded = calculate_heuristics(expanded, map, destination_id, type_preference)
        expanded = update_f(expanded)
        frontier = insert_cost_f(expanded, remaining)
    return None


def Astar_multiple_origins(coord, destination_id, map, type_preference=0):
    """
     Run A* from every station closest to the given coordinates and keep the
     lowest-f route.
     Format of the parameter is:
        Args:
            coord (list): Two REAL values with a point in the city
            destination_id (int): Final station id
            map (object of Map class): All the map information
            type_preference: INTEGER Value to indicate the preference selected
        Returns:
            optimal_path (Path Class): Best route among the closest origin stations
    """
    origin_ids = coord2station(coord, map)
    best_path = None
    for origin_id in origin_ids:
        candidate = Astar(origin_id, destination_id, map, type_preference)
        if candidate is None:
            continue
        if best_path is None or candidate.f < best_path.f:
            best_path = candidate
    return best_path

import heapq

class Router:
    def __init__(self, name):
        self.name = name
        self.neighbors = {}
        self.routing_table = {}

    def add_neighbor(self, neighbor, link_cost):
        self.neighbors[neighbor] = link_cost
        # Add direct route to neighbor in the routing table
        self.routing_table[neighbor.name] = {'cost': link_cost, 'next_hop': neighbor.name}

    def update_routing_table(self, routers):
        updated = False
        print(f"\nUpdating routing table for Router {self.name} using Dijkstra's algorithm:")

        # Initialize distances
        distances = {router.name: float('inf') for router in routers.values()}
        distances[self.name] = 0
        previous_hops = {router.name: None for router in routers.values()}
        priority_queue = [(0, self.name)]

        while priority_queue:
            current_distance, current_router = heapq.heappop(priority_queue)
            
            if current_distance > distances[current_router]:
                continue

            for neighbor, link_cost in routers[current_router].neighbors.items():
                distance = current_distance + link_cost
                if distance < distances[neighbor.name]:
                    distances[neighbor.name] = distance
                    previous_hops[neighbor.name] = current_router
                    heapq.heappush(priority_queue, (distance, neighbor.name))
                    print(f"\tFound shorter path to {neighbor.name} via {current_router}, cost: {distance}")

        # Update routing table based on shortest paths found
        for dest_router, cost in distances.items():
            if dest_router != self.name:
                next_hop = dest_router
                # Trace back the path to find the immediate next hop
                while previous_hops[next_hop] != self.name:
                    next_hop = previous_hops[next_hop]

                if (dest_router not in self.routing_table or
                        self.routing_table[dest_router]['cost'] > cost):
                    self.routing_table[dest_router] = {'cost': cost, 'next_hop': next_hop}
                    updated = True
                    print(f"\tUpdated route to {dest_router} via {next_hop}, cost: {cost}")

        return updated

    def display_routing_table(self):
        print(f"\nRouting table for Router {self.name}:")
        print("Destination Router\tCost\tNext Hop")
        for dest_router, route_info in self.routing_table.items():
            print(f"{dest_router}\t\t\t{route_info['cost']}\t{route_info['next_hop']}")

def simulate_ospf():
    routers = {}

    # Input number of routers
    num_routers = int(input("Enter the number of routers: "))
    
    # Create routers
    for i in range(num_routers):
        name = input(f"Enter name for Router {i + 1}: ")
        routers[name] = Router(name)

    # Define neighbors and costs
    for router_name in routers.keys():
        neighbor_count = int(input(f"\nEnter number of neighbors for Router {router_name}: "))
        for _ in range(neighbor_count):
            neighbor_name = input(f"Enter the neighbor's name for Router {router_name}: ")
            link_cost = int(input(f"Enter the cost of the link between {router_name} and {neighbor_name}: "))
            routers[router_name].add_neighbor(routers[neighbor_name], link_cost)

    # Initial routing table display
    for router in routers.values():
        router.display_routing_table()

    # Simulate OSPF updates stepwise
    round_num = 1
    while True:
        print(f"\n--- Round {round_num} ---")
        updated = False
        for router in routers.values():
            if router.update_routing_table(routers):
                updated = True

        # Display routing tables after each round
        for router in routers.values():
            router.display_routing_table()

        if not updated:
            print("\nNo more updates. Simulation complete.")
            break
        round_num += 1

if __name__ == "__main__":
    simulate_ospf()

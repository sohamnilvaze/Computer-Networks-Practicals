class Router:
    def __init__(self, name):
        self.name = name
        self.routing_table = {}
        self.neighbors = []

    def add_neighbor(self, neighbor, common_ip):
        self.neighbors.append((neighbor, common_ip))
        # Add direct route to neighbor
        self.routing_table[common_ip] = {'hop_count': 1, 'next_hop': neighbor.name}

    def add_direct_link(self, ip_address):
        # Add direct link to routing table
        self.routing_table[ip_address] = {'hop_count': 1, 'next_hop': self.name}

    def update_routing_table(self):
        updated = False
        print(f"\nUpdating routing table for Router {self.name}:")
        for neighbor, common_ip in self.neighbors:
            print(f"\tChecking updates from Router {neighbor.name} via IP {common_ip}:")
            for dest_ip, route_info in neighbor.routing_table.items():
                new_hop_count = route_info['hop_count'] + 1
                if (dest_ip not in self.routing_table or
                    new_hop_count < self.routing_table[dest_ip]['hop_count']):
                    self.routing_table[dest_ip] = {'hop_count': new_hop_count, 'next_hop': neighbor.name}
                    updated = True
                    print(f"\t\tUpdated route to {dest_ip} via {neighbor.name}, hop count: {new_hop_count}")
                else:
                    print(f"\t\tNo update for {dest_ip}")
        return updated

    def display_routing_table(self):
        print(f"\nRouting table for Router {self.name}:")
        print("Destination IP\tHop Count\tNext Hop")
        for dest_ip, route_info in self.routing_table.items():
            print(f"{dest_ip}\t\t{route_info['hop_count']}\t\t{route_info['next_hop']}")

def simulate_rip():
    routers = {}
    
    # Input number of routers
    num_routers = int(input("Enter the number of routers: "))
    
    # Create routers
    for i in range(num_routers):
        name = input(f"Enter name for Router {i + 1}: ")
        routers[name] = Router(name)

    # Define neighbors and common IPs
    for router_name in routers.keys():
        neighbor_count = int(input(f"\nEnter number of neighbors for Router {router_name}: "))
        for _ in range(neighbor_count):
            neighbor_name = input(f"Enter the neighbor's name for Router {router_name}: ")
            common_ip = input(f"Enter the common IP address between {router_name} and {neighbor_name}: ")
            routers[router_name].add_neighbor(routers[neighbor_name], common_ip)

    # Input other directly connected links
    for router_name in routers.keys():
        direct_link_count = int(input(f"\nEnter the number of directly connected links for Router {router_name}: "))
        for _ in range(direct_link_count):
            ip_address = input(f"Enter directly connected IP address for Router {router_name}: ")
            routers[router_name].add_direct_link(ip_address)

    # Initial routing table display
    for router in routers.values():
        router.display_routing_table()

    # Simulate the RIP updates stepwise
    round_num = 1
    while True:
        print(f"\n--- Round {round_num} ---")
        updated = False
        for router in routers.values():
            if router.update_routing_table():
                updated = True

        # Display routing tables after each round
        for router in routers.values():
            router.display_routing_table()

        if not updated:
            print("\nNo more updates. Simulation complete.")
            break
        round_num += 1

if __name__ == "__main__":
    simulate_rip()

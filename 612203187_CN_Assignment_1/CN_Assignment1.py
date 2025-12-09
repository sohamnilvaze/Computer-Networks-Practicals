def get_subnet_mask(cidr_notation):
    mask_bits = int(cidr_notation[1:])
    mask = (0xFFFFFFFF << (32 - mask_bits))
    mask_octets = [
        str((mask >> 24) & 0xFF),
        str((mask >> 16) & 0xFF),
        str((mask >> 8) & 0xFF),
        str(mask & 0xFF)
    ]
    return '.'.join(mask_octets)

def no_of_subnetsC(cidr_notation):
    mask_bits=int(cidr_notation[1:])
    req=mask_bits-24
    noofsubnets= 2 ** (req);
    return noofsubnets

def no_of_subnetsB(cidr_notation):
    mask_bits=int(cidr_notation[1:])
    req=mask_bits-16
    noofsubnets= 2 ** (req);
    return noofsubnets

def no_of_subnetsA(cidr_notation):
    mask_bits=int(cidr_notation[1:])
    req=mask_bits-8
    noofsubnets= 2 ** (req);
    return noofsubnets

def noofipaddress(cidr_notation):
    mask_bits=int(cidr_notation[1:])
    req=32-mask_bits
    noofip=2 ** (req)
    return noofip



def and_addr(ip1, ip2):
    octets1 = ip1.split('.')
    octets2 = ip2.split('.')
    
    result_octets = []
    for i in range(len(octets1)):
        result_octet = int(octets1[i]) & int(octets2[i])
        result_octets.append(str(result_octet))
    result = '.'.join(result_octets)
    return result

def or_addr(ip1, ip2):
    octets1 = ip1.split('.')
    octets2 = ip2.split('.')
    
    result_octets = []
    for i in range(len(octets1)):
        result_octet = int(octets1[i]) | int(octets2[i])
        result_octets.append(str(result_octet))
    result = '.'.join(result_octets)
    return result

def not_addr(ipAddr):
    octets = ipAddr.split('.')
    result_octets = []

    for octet in octets:
        result_octet = 255 - int(octet)
        result_octets.append(str(result_octet))

    result = '.'.join(result_octets)
    return result

def increment_ip(ipAddr):
    octets = ipAddr.split('.')
    for i in range(len(octets) - 1, -1, -1):
        octets[i] = str(int(octets[i]) + 1)
        if int(octets[i]) <= 255:
            break
        octets[i] = '0'
    result = '.'.join(octets)
    return result

def decrement_ip(ipAddr):
    octets = ipAddr.split('.')
    for i in range(len(octets) - 1, -1, -1):
        octets[i] = str(int(octets[i]) - 1)
        if int(octets[i]) >= 0:
            break
        octets[i] = '255'
    result = '.'.join(octets)
    return result

def calculate_ip_count(subnet_mask):
    if '/' in subnet_mask:
        cidr = int(subnet_mask.split('/')[1])
        mask_bits = cidr
    else:
        octets = subnet_mask.split('.')
        mask_bits = 0
        for octet in octets:
            octet_int = int(octet)
            while octet_int > 0:
                mask_bits += (octet_int & 1)
                octet_int >>= 1
    host_bits = 32 - mask_bits
    ip_count = 2 ** host_bits
    return ip_count

def cidr_to_subnet_mask(cidr):
    mask = (0xffffffff >> (32 - int(cidr))) << (32 - int(cidr))
    return '.'.join([str((mask >> (i * 8)) & 0xff) for i in range(4)[::-1]])

ip = input("Enter the IP address: ")
subnet_type_input = input("Enter the subnet mask or CIDR in form of /n:")
class_type=input("Enter the type A/B/C:-")

subnet_input=get_subnet_mask(subnet_type_input)

if '/' in subnet_input:
    subnet_mask = cidr_to_subnet_mask(subnet_input.split('/')[1])
else:
    subnet_mask = subnet_input

network_id = and_addr(ip, subnet_mask)
broadcast_id = or_addr(network_id, not_addr(subnet_mask))
first_id =  increment_ip(network_id)
last_id = decrement_ip(broadcast_id)
ip_count = calculate_ip_count(subnet_mask)

# print(f"The subnet mask in decimal: {subnet_input}")
# print(f"The number of subnets is: {no_of_subnets(subnet_type_input)}")
# print(f"The number of IP Address per subnet are: {noofipaddress(subnet_type_input)} ")
# print(f"The network id: {network_id}")
# print(f"The broadcast id: {broadcast_id}")
# print(f"The First Usable Host Addr: {first_id}")
# print(f"The Last Usable Host Addr: {last_id}")
# print(f"The Number of usable IP Addrs: {ip_count - 2}")

if(class_type=='C'):
    print(f"The subnet mask in decimal: {subnet_input}")
    print(f"The number of subnets is: {no_of_subnetsC(subnet_type_input)}")
    print(f"The number of IP Address per subnet are: {noofipaddress(subnet_type_input)} ")
    print(f"The network id: {network_id}")
    print(f"The broadcast id: {broadcast_id}")
    print(f"The First Usable Host Addr: {first_id}")
    print(f"The Last Usable Host Addr: {last_id}")
    print(f"The Number of usable IP Addrs: {ip_count - 2}")

elif(class_type=='B'):
    print(f"The subnet mask in decimal: {subnet_input}")
    print(f"The number of subnets is: {no_of_subnetsB(subnet_type_input)}")
    print(f"The number of IP Address per subnet are: {noofipaddress(subnet_type_input)} ")
    print(f"The network id: {network_id}")
    print(f"The broadcast id: {broadcast_id}")
    print(f"The First Usable Host Addr: {first_id}")
    print(f"The Last Usable Host Addr: {last_id}")
    print(f"The Number of usable IP Addrs: {ip_count - 2}")

elif(class_type=='A'):
    print(f"The subnet mask in decimal: {subnet_input}")
    print(f"The number of subnets is: {no_of_subnetsA(subnet_type_input)}")
    print(f"The number of IP Address per subnet are: {noofipaddress(subnet_type_input)} ")
    print(f"The network id: {network_id}")
    print(f"The broadcast id: {broadcast_id}")
    print(f"The First Usable Host Addr: {first_id}")
    print(f"The Last Usable Host Addr: {last_id}")
    print(f"The Number of usable IP Addrs: {ip_count - 2}")





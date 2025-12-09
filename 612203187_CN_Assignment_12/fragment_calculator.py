def calculate_offset(MTU):
    temp = MTU - 20
    if(temp%8==0):
        return temp , temp/8
    else:
        rem=temp % 8
        return temp-rem, (temp-rem)/8

def calculate_fragments(packet_size, fragment_offset, fragment_size,no_of_fragments):
    actual_size=packet_size-20
    fragments_size=[]
    fragments_offset=[]
    offset=0

    while(actual_size>fragment_size):
        fragments_size.append(fragment_size)
        fragments_offset.append(offset)
        offset=offset+fragment_offset
        actual_size=actual_size-fragment_size
        no_of_fragments+=1
    
    if(actual_size>0):
        fragments_size.append(actual_size)
        fragments_offset.append(offset)
        no_of_fragments+=1

    return fragments_size, fragments_offset, no_of_fragments

packet_size=int(input("Enter the packet size:-"))
MTU=int(input("Enter the maximum transmission unit size:-"))

fragment_size , fragment_offset = calculate_offset(MTU)

fragments_size=[]
fragments_offset=[]
fragments_size , fragments_offset, no_of_fragments =calculate_fragments(packet_size,fragment_offset, fragment_size,0)

print("The number of frgaments generated are:-",no_of_fragments)
print("The fragment offset calculated is:-",fragment_offset)
print("\nInformation of each fragment:-\n")

for i in range(no_of_fragments):
    print(f"Fragment number { i+1 } --> \n")
    print(f"Data in fragment:- { fragments_size[i] } \n")
    print(f"The fragment offset is :- { fragments_offset[i]} \n")


    


    




def main():
    pop = int(input("Enter in the total number of people:  "))
    count = int(input("Enter in how many Hotdogs each guest is expected to consume:  "))
    dogs = ((pop*count)/10)
    if dogs%1!=0:
        dogs = ((pop*count)//10)+1

    leftDogs = (dogs*10)-(pop*count)
    buns = ((pop*count)/8)

    if buns%1!=0:
        buns = ((pop*count)//8)+1

    leftBuns = (buns*8)-(pop*count)

    print("\nThe minimum number of packages of hot dogs required: ",dogs)
    print("The minimum number of packages of hot dog buns required: ",buns)
    print("The number of hot dogs that will be left over: ",leftDogs)
    print("The number of hot dog buns that will be left over: ",leftBuns)
main()
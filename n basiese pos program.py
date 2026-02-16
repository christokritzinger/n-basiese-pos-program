# n basiese pos program wat producte in lyse stoor en n totaal uitwerk.

#funksie wat alle items en totaal wys
def display_cart(cart):
    total = 0

    print("Items in cart:")
    print("---------------------")

    #for-each loop om deur items op lys te gaan
    for item in cart:
        name = item[0]
        price = item[1]
        print(name, "R{:.2f}".format(price))
        total += price

    print("---------------------")
    print("Total: R{:.2f}".format(total))

#hoof funksie
def main():

    #lys van items wat jy will koop
    cart = []

    #while loop om items by 'cart' te sit tot
    #sentienel waarde getik word om loop te break
    while True:
        print("1. Add item")
        print("2. Remove Item to cart")
        print("3. Display cart")
        print("4. Exit")

        #kry keuse van 'user'
        choice = input("Enter your choice(1-4): ")

        #sentienel waarde om loop te breuk
        if choice == "4":
            print("Exiting...")
            break
        #sit n item by you cart
        elif choice == "1":
            name = input("Enter your items name: ")
            price = float(input("Enter your items price: "))

            #stored as a tuple
            cart.append((name, price))

        #haal n item van jou cart af
        elif choice == "2":

            #kry naam van item wat jy will af haal
            name = input("Enter product name you want to remove: ")

            #verwyder item as hy gevind word in cart
            for item in cart:
                if item[0] == name:
                    cart.remove(item)
                    print("Item removed!")
                    break
            else:
                print("Item not in cart!")

        #wys cart
        elif choice == "3":
            display_cart(cart)

        #As die 'user' n keuse intik wat nie bestaan wys 'error'
        else:
            print("Invalid choice!")

#hardloop die program deur jou hoof funksie te roep
main()
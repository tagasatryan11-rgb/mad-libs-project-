#before this part you should have created (as it is written in TumoPath):  Allows the user to pick one of the templates 
#even if you are using only one template I recomend you to use "if" and "else", for example smth like this:
#print("Choose a story template:")
#print("1. Space story")
#choice = input("Type 1: ")
#if choice == "1":
#    space_story()
#else:
#    print("No other template available yet.")

def space_story():
    transport = input("Type a transport: ")
    name = input("Type a name: ")
    noun = input("Type a noun: ")
    planet = input("Type a planet name: ")
    adjective = input("Type an adjective: ")
    verb1 = input("Type a verb: ")
    verb2 = input("Type another verb: ") #you should have had an input from user, in TumoPath: Asks the user to input words. “Type number”, for example 

    story = f"""
Yesterday I flew to space on a {transport}.
With me was {name}, who brought a {noun}.
On planet {planet}, we met a {adjective} alien.
It asked us to {verb1}, but we decided to {verb2} and return home.
"""            #this part is very good, liked that you used f-strings here

    print("Space Adventure Story:")
    print(story)


def main():
    space_story()


if __name__ == "__main__": #_name_sss doesn't exist, shoul have been _name_))
    main()

#wish good luck in further projects! have a nice day :)

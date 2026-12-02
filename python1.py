
import os
import time

while True:
    input1 = input("ENTER THE DIRECTORY PATH: \t")

    if os.path.exists(input1):
        os.chdir(input1)
        print(f"WE ARE IN: {input1}")

        
        print("D = SHOW ALL FILES/FOLDERS")
        print("F = CHOSE THE EXTENSION OF THE FILE YOU WANT TO SHOW")
        print("E = EXIT THE PROGRAM")

        input2 = input("")

        a = os.listdir()

        if input2.lower().strip() == "d":
            for i in a:
                print(f"{i},")
            time.sleep(1)
            print("WANT TO HAVE THEM IN \"\"")
            input3 = input("TYPE: 'YES' \n")
            print("")
            if input3.lower().strip() == "yes":
                for i1 in a:
                    print(f"\"{i1}\",")

        elif input2.lower().strip() == "f":

            input5 = input("TYPE THE EXTENSION: \t")
            good_input1 = input5.lower().strip()

            for x in a:
                if x.endswith(good_input1):
                    print(f"{x},")
            print("")
            print("WANT TO HAVE THEM IN \"\"")
            input4 = input("TYPE: 'YES' \n")
            if input4.lower().strip() == "yes":
                for x1 in a:
                    if x1.endswith(good_input1):
                        print(f"\"{x1}\",")

        elif input2.lower().strip() == "e":
            print("YOU CLOSED THE PROGRAM")
            exit()

        else:
            print("INVALID OPTION")

    else:
        print("WE COULDNT FIND THE PATH")
        exit()

x=input()
if not x.isdigit() and '-' not in x:
    print("The score must be composed of digits")
else:
    x=int(x)
    if x>100 or x<0:
        print("The score is out of range") 
    else:
        if x<20:
            rank = 5;
        elif x<40:
            rank = 4;
        elif x<60:
            rank = 3;
        elif x<80:
            rank = 2;
        else:
            rank = 1;

        print(rank)
input()

import sys
from file_handler import read_input
from calculator import no_of_hexagons
def main():
    file=sys.argv[1]
    print(file)
    data=read_input(file)
    for i in data:
        side=i['side']
        for j in i['care_areas']:
            n=no_of_hexagons(i,side)
            sum=sum+n
            print(n)
    
    print(sum)
if __name__=="__main__":
    main()
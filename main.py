import sys
from file_handler import read_input,write_output
from calculator import no_of_centers
def main():
    file=sys.argv[1]
    print(file)
    data=read_input(file)
    result=[]
    for i in data:
        side=i['side']
        centers=[]
        ans=[]
        for j in i['care_areas']:
            ans=no_of_centers(j,side)
            centers.extend(ans)
        result.append(centers)
    write_output(result,"output.json")
if __name__=="__main__":
    main()
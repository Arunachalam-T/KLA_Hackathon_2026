import json

def read_input(filename):
    with open(filename,'r') as file:
        data=json.load(file)
    return data

def write_output(result):
    with open(filename,'w') as file:
        json.dump(result,filename,indent=4)
    
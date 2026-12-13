import json
import math
from decimal import Decimal
from calculator import format_min_decimals
def read_input(filename):
    with open(filename,'r') as file:
        data=json.load(file)
    return data
#def _decimal_default(obj):
 #   if isinstance(obj, Decimal):
  #      return float(obj)
   # raise TypeError(f"Object of type {type(obj).__name__} is not JSON serializable")
#
def write_output(result,filename):
    #print(result)
    with open(filename,'w') as file:
        json.dump(result,file,indent=4)
print(math.sqrt(3))
print(Decimal(3).sqrt())

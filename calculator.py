import math
def generate_corners(val):
    x=val[0]
    y=val[1]
    wid=val[2]
    h=val[3]
    corner=[]
    corners=[]

def no_of_hexagons(rect,side):
    h_rect=rect[3]
    w_rect=rect[2]
    n=(math.ceil(w_rect/(side*(3**0.5)))-0.5)*(math.ceil((2/3)*((h_rect/side)-0.5)))
    return n
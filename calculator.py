import math
from decimal import Decimal

def format_min_decimals(num):
    s = f"{num:.15f}".rstrip('0')
    if '.' in s:
        decimals = len(s.split('.')[1])
        if decimals < 6:
            return "%.6f" % num
    return s

def no_of_centers(rect, side):
    x0,y0,w_rect,h_rect=rect
    dy=side*math.sqrt(3)
    dx=1.5*side
    #y_offset=dy/2.0
    #x_offset=side
    x_offset=side*0.5
    y_offset=0.0
    n_cols = max(1, math.ceil((w_rect + 0.5 * side) / dx))
    centers=[]
    for c in range(n_cols):
        col_shift=0.5*(c%2)
        n_rows = max(1, math.ceil((h_rect + 0.5 * dy) / dy - col_shift))
        xc=x0+x_offset+c*dx
        for r in range(n_rows):
            lst=[]
            yc= y0+y_offset+(r+col_shift)*dy
            lst.append(format_min_decimals(xc))
            lst.append(format_min_decimals(yc))
            centers.append(lst)
        
    return centers

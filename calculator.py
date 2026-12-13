import math
from decimal import Decimal

def format_min_decimals(num):
    s = f"{num:.15f}".rstrip('0')
    if '.' in s:
        decimals = len(s.split('.')[1])
        if decimals < 6:
            return "%.6f" % num
    return s

def no_of_centers(rect,side):
    x0,y0,w_rect,h_rect=rect
    dy=side*math.sqrt(3)
    dx=1.5*side
    x_offset=side*0.5
    y_offset=0.0
    n_cols=max(1,math.ceil((w_rect-x_offset+side)/dx))
    centers=[]
    for c in range(n_cols):
        col_shift=0.5*(c%2)
        xc=x0+x_offset+c*dx
        if xc-side>=x0+w_rect:
            continue
        n_rows=max(1,math.ceil((h_rect-(y_offset+col_shift*dy)+0.5*dy)/dy))
        for r in range(n_rows):
            yc=y0+y_offset+(r+col_shift)*dy
            if yc-0.5*dy>=y0+h_rect:
                continue
            centers.append([format_min_decimals(xc),format_min_decimals(yc)])
    return centers


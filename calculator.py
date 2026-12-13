import math
from decimal import Decimal

def format_min_decimals(num):
    s = f"{num:.15f}".rstrip('0')
    if '.' in s:
        decimals = len(s.split('.')[1])
        if decimals < 6:
            return round(float(num), 6)
    return float(num)


def no_of_centers(rect,side):
    x0,y0,w_rect,h_rect=rect
    dy=side*math.sqrt(3)
    dx=1.5*side
    c_start=math.floor((x0-side)/dx)
    c_end=math.ceil((x0+w_rect+side)/dx)
    centers=[]
    for c in range(c_start,c_end+1):
        xc=c*dx
        if xc+side<=x0 or xc-side>=x0+w_rect:
            continue
        col_shift=0.5*(c%2)
        r_start=math.floor((y0-0.5*dy)/dy-col_shift)
        r_end=math.ceil((y0+h_rect+0.5*dy)/dy-col_shift)
        for r in range(r_start,r_end+1):
            yc=(r+col_shift)*dy
            if yc+0.5*dy<=y0 or yc-0.5*dy>=y0+h_rect:
                continue
            centers.append([format_min_decimals(xc),format_min_decimals(yc)])
    return centers

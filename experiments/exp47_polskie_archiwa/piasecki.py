"""Compare the two incomplete endings in full-size archive coordinates."""
from pathlib import Path
import csv

HERE=Path(__file__).resolve().parent
# Approximate centres picked manually from the last full line and following line.
# x coordinates in the resized crops, subsequently mapped to full scan pixels.
# (x0, y0, crop width, resized width, preceding row x, tail x, tail y)
PAGES={
 '4938_11':(268,1150,2064,1620,
   [70,150,225,300,378,454,530,600,694,768,840,925,1000,1073,1151,1225,1309,1380,1450,1535],
   [74,218,610,762,919],[173,171,182,179,174]),
 '4980_4':(216,1104,2064,1620,
   [60,140,225,300,365,450,524,610,672,763,840,924,999,1075,1136,1200,1290,1370,1450,1535],
   [70,222,613,759,918,1140],[171,180,185,189,193,201])}

def measure():
    for key,(left,top,width,display,points,tail,ys) in PAGES.items():
        n=len(points)
        centre=(n-1)/2
        step=sum(x*(i-centre) for i,x in enumerate(points))/sum((i-centre)**2 for i in range(n))
        start=sum(points)/n-centre*step
        for j,(x,y) in enumerate(zip(tail,ys),1):
            t=1+(x-start)/step
            near=1+min(range(n),key=lambda i:abs(points[i]-x))
            yield key,j,round(left+x*width/display),round(top+y*width/display),round(t,2),near

if __name__=='__main__':
    with (HERE/'piasecki.tsv').open('w',encoding='utf-8',newline='') as f:
        out=csv.writer(f,delimiter='\t',lineterminator='\n')
        out.writerow(['scan','mark','x','y','fit_column','nearest_column'])
        out.writerows(measure())

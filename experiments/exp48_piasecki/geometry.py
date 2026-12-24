from PIL import Image
import numpy as np
from scipy.ndimage import gaussian_filter
from pathlib import Path
import sys
anchors={
"4937_5":[(302,550),(2180,574),(303,2413),(2176,2422),20],
"4939_16":[(332,579),(2235,551),(339,2432),(2205,2385),20],
"4938_10":[(330,584),(2201,560),(335,2440),(2205,2450),20],
"4938_11":[(367,595),(2250,623),(365,1284),(2225,1309),8],
"4980_2":[(1005,1302),(2680,1325),(995,2972),(2680,2986),20],
"4980_3":[(321,578),(2210,571),(339,2436),(2206,2410),20],
"4980_4":[(317,535),(2177,595),(290,1215),(2190,1270),8],
"4980_5":[(267,757),(2150,713),(260,2600),(2140,2520),20]}
def calc(root):
 all=[]
 for k,(a,b,c,h,n) in anchors.items():
  im=np.array(Image.open(root / (k+'.'+ 'jpg')).convert('L'),dtype=float)
  im=im.astype('float32')
  v=gaussian_filter(im,6)-im
  ink=gaussian_filter(np.maximum(0,v-18),[5,2])
  tab=np.zeros((20,20,4))*np.nan
  for i,r in enumerate(np.linspace(0,1,n)):
   for j,s in enumerate(np.linspace(0,1,20)):
    x,y=np.rint(np.array([a,b,c,h]).T@np.array([(1-r)*(1-s),(1-r)*s,r*(1-s),r*s])).astype(int)
    patch=ink[y-44:y+45,x-36:x+37]
    y0=int(np.argmax(patch.sum(1)*np.exp(-.5*(np.arange(-44,45)/31)**2)))-44
    win=ink[y+y0-17:y+y0+18,x-42:x+43]
    tab[i,j]=[y0,win.mean(),(win.sum(0)@np.arange(-42,43))/(1e-3+win.sum()),y+y0]
  all.append(tab)
 return np.array(all)

def center(Z):
 m=Z.mean(-1,keepdims=True)
 x=np.arange(20)-9.5
 return Z-m-((Z-m)*x).sum(-1,keepdims=True)*x/(x*x).sum()
def cor(a,b):
 mask=np.isfinite(a+b)
 return np.corrcoef(a[mask],b[mask])[0,1]

def stats(x,y):
 return np.array([cor(x,np.rot90(y,i)) for i in range(4)]+
                 [cor(x,np.rot90(x,2)),cor(y,np.rot90(y,2))])

def report(Q):
 X=center(Q[:,:,:,2])
 Y=center(Q[:,:,:,0])
 x,y=[np.nanmean(z[2:],axis=0) for z in (X,Y)]
 print('primary',np.round(stats(x,y),3))
 for i,k in enumerate(anchors):
  print(k, 'vs other primary pages',
   np.round([cor(z[i],np.nanmean(z[[j for j in range(2,8) if i!=j]],axis=0)) for z in (X,Y)],3))
 print('controls only',np.round(stats(X[:2].mean(0),Y[:2].mean(0)),3))
 print('full primary grids',np.round(stats(*[z[[2,4,5,7]].mean(0) for z in (X,Y)]),3))
 # Compare each cyclic column shift to the observed registration.
 def contrast(x,y):
  return cor(x,np.rot90(y))-cor(x,np.rot90(y,3))
 print('shift control',np.round([contrast(np.roll(x,i,axis=1),y) for i in range(20)],3))

if __name__=='__main__':
 report(calc(Path(sys.argv[1])))

import numpy as np, runpy
import os; D=os.path.join(os.path.dirname(os.path.abspath(__file__)),'data')+'/'
T=runpy.run_path(D+'table20.py'); L=runpy.run_path(D+'table20b.py')
x=np.array(T['INV_PA']); e1=np.array(T['E1']); e123=np.array(T['E1_23']); e23=np.array(T['E_23']); b=T['B_PRINTED']
print('means %.4f %.4f'%(e23.mean(),e23[:23].mean()))
A=e123/(1+b*x); B=e123-61.13*b*x
rows=np.arange(1,59); keep=~np.isin(rows,[1,5,7,15,17])
rms=lambda d: np.sqrt(np.mean(d**2))
print('rms A all %.4f set-aside %.4f ; B %.4f %.4f'%(rms(e23-A),rms((e23-A)[keep]),rms(e23-B),rms((e23-B)[keep])))
print('within .025: A %d B %d'%((abs(e23-A)<=.025).sum(),(abs(e23-B)<=.025).sum()))
y=(e23-A)[keep]; z=(B-A)[keep]; c=(y@z)/(z@z); r=y-c*z; se=np.sqrt(r@r/(len(y)-1)/(z@z))
print('regression coef %.3f se %.3f'%(c,se))
print('B-rule outliers',[(i,round(d,3)) for i,d in zip(rows,e23-B) if abs(d)>.025])
print('rows15,17 rule B %.3f %.3f printed %.2f %.2f'%(B[14],B[16],e23[14],e23[16]))
# fresh from e1
F=e1**(2/3); F*= e123[keep].mean()/F[keep].mean()
print('e1^(2/3) from printed e1 vs printed col, rows diff>.025:',[(i,round(d,3)) for i,d in zip(rows,F-e123) if abs(d)>.025])
print('first23 mean: printed %.4f ruleB(15/17 swapped) %.4f'%(e23[:23].mean(),B[:23].mean()))
# left half
R=np.array(L['ROWS']); Tc,V,tg,v1,vv=R.T
prod=v1*tg; print('v1*tg ~1 rows',[ (i,round(p,5)) for i,p in zip(rows,prod) if abs(p-1)<.001], 'median',np.median(prod))
dist=np.median(prod); v1c=np.where(abs(prod-1)<.001,dist/tg,v1)
K=e1*V/(vv*np.sqrt(v1c))
Xm=np.stack([np.ones(58),Tc-23],1); lk=np.log(K); good=abs(lk-np.median(lk))<.03
for it in range(10):
    cf=np.linalg.lstsq(Xm[good],lk[good],rcond=None)[0]; res=lk-Xm@cf; good=abs(res)<.0025
print('K = e1 V/((v1+v2)0 sqrt(v1)) relative departures above 0.25%:',[(int(i),round(100*r,2)) for i,r in zip(rows,res) if abs(r)>.0025])
print('temperature coefficient of K %.5f per degree ; rms of the other %d rows %.3f%%'%(cf[1],good.sum(),100*res[good].std()))
print('v1*t_g in rows 13, 28: %.4f %.4f'%(prod[12],prod[27]))

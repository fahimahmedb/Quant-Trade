import numpy as np

def fit(X,y,lam=1):
 X=np.asarray(X,dtype=float);y=np.asarray(y,dtype=float);mu=X.mean(0);sd=X.std(0)
 if np.any(sd<1e-12):raise ValueError('zero variance')
 z=(X-mu)/sd;ym=y.mean()
 b=np.linalg.solve(z.T@z+lam*np.eye(z.shape[1]),z.T@(y-ym))
 return lambda x:ym+(np.asarray(x)-mu)/sd@b

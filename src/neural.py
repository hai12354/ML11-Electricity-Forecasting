"""Mạng dự báo 24 đầu ra, huấn luyện theo thứ tự ngày."""
import time
import joblib
import numpy as np
import pandas as pd
from sklearn.neural_network import MLPRegressor

def inputs(y,d):
    from src.features import local_scale
    s=local_scale(y,d)
    return np.stack([y[d-j]/s for j in range(14,0,-1)],2).reshape(-1,14,24).clip(0,12)

def network(kind):
    import torch.nn as nn
    if kind=='GRU':
        class Recurrent(nn.Module):
            def __init__(self):
                super().__init__()
                self.rnn=nn.GRU(24,48,batch_first=True)
                self.head=nn.Linear(48,24)
            def forward(self,x):
                return self.head(self.rnn(x)[0][:,-1])
        return Recurrent()
    return nn.Sequential(nn.Flatten(),nn.Linear(336,128),nn.ReLU(),nn.Linear(128,64),nn.ReLU(),nn.Linear(64,24))

def fit(kind,x,y,v,t,folder,epochs):
    cpu=kind=='MLP_CPU'
    last=folder/(kind+'_last.joblib')
    best=folder/(kind+'.joblib')
    history=[]
    if cpu:
        net=MLPRegressor(hidden_layer_sizes=(128,64),batch_size=512,shuffle=False,random_state=110,learning_rate_init=.001)
        if last.exists():net,history=joblib.load(last)
        def predict(z):return net.predict(z.reshape(len(z),-1))
    else:
        import torch
        torch.manual_seed(110)
        device='cuda' if torch.cuda.is_available() else 'cpu'
        net=network(kind).to(device)
        opt=torch.optim.Adam(net.parameters(),lr=.001)
        amp=torch.amp.GradScaler('cuda',enabled=device=='cuda')
        if last.exists():
            state,optim,sc,history=joblib.load(last)
            net.load_state_dict(state)
            opt.load_state_dict(optim)
            amp.load_state_dict(sc)
        def predict(z):
            with torch.no_grad():
                return net(torch.from_numpy(z).to(device)).cpu().numpy()
    for epoch in range(len(history),epochs):
        if history and len(history)-1-np.argmin([a[2] for a in history])>=4:break
        start=time.perf_counter()
        if cpu:net.partial_fit(x.reshape(len(x),-1),y)
        else:
            for i in range(0,len(x),512):
                opt.zero_grad()
                with torch.autocast(device,enabled=device=='cuda'):
                    loss=torch.nn.functional.mse_loss(net(torch.from_numpy(x[i:i+512]).to(device)),torch.from_numpy(y[i:i+512]).to(device))
                amp.scale(loss).backward()
                amp.step(opt)
                amp.update()
        tr=float(np.mean((predict(x)-y)**2))
        val=float(np.mean((predict(v)-t)**2))
        if not history or val<min(a[2] for a in history):
            joblib.dump(net if cpu else {k:r.cpu() for k,r in net.state_dict().items()},best)
        history.append([epoch+1,tr,val,time.perf_counter()-start])
        tmp=last.with_suffix('.tmp')
        joblib.dump((net,history) if cpu else (net.state_dict(),opt.state_dict(),amp.state_dict(),history),tmp)
        tmp.replace(last)
    return pd.DataFrame(history,columns=['epoch','train','validation','seconds'])

def infer(kind,folder,z):
    obj=joblib.load(folder/(kind+'.joblib'))
    if kind=='MLP_CPU':return obj.predict(z.reshape(len(z),-1))
    import torch
    net=network(kind)
    net.load_state_dict(obj)
    with torch.no_grad():return net(torch.from_numpy(z)).numpy()

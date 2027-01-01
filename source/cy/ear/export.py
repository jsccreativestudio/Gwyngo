"""Packs the trained listener for the phone. python3 export.py model.pkl source/app/cy-ear.bin"""
import sys,pickle;from score import *
o=fold(*pickle.load(open(sys.argv[1],'rb')));H=[];B=b''
for k,a in o.items():
    a=np.asarray(a,np.float32)
    if k[0] in 'cpdo' and not k.endswith('b') and not k.startswith('pb'):
        ax=tuple(range(a.ndim-1));s=np.abs(a).max(ax);s=np.where(s>0,s/127,1).astype('<f4');q=np.clip(np.round(a/s),-127,127).astype(np.int8);H.append([k,list(a.shape),'q',len(B)]);B+=s.tobytes()+q.tobytes()
    else:H.append([k,list(a.shape),'f',len(B)]);B+=a.astype('<f4').tobytes()
h=json.dumps({'t':H,'nb':NB,'dil':DIL}).encode();open(sys.argv[2],'wb').write(struct.pack('<I',len(h))+h+B);print(len(B)+len(h)+4)

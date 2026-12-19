# Python driver for brace/fluid/lbm.c: feed an initial velocity field, iterate over the velocity samples it streams back.
import os, struct, subprocess, numpy as np
HERE=os.path.dirname(os.path.abspath(__file__)); BIN=os.path.join(HERE,'lbm_c')
def build():
    if not os.path.exists(BIN) or os.path.getmtime(BIN)<os.path.getmtime(os.path.join(HERE,'lbm.c')):
        subprocess.run(['gcc','-O3','-march=native','-fopenmp','-o',BIN,os.path.join(HERE,'lbm.c')],check=True)
def run(u0,tau,steps,every):
    build(); N=u0.shape[1]; M=N**3
    p=subprocess.Popen([BIN],stdin=subprocess.PIPE,stdout=subprocess.PIPE)
    p.stdin.write(struct.pack('<iiid',N,steps,every,tau)+np.ascontiguousarray(u0,dtype='<f8').tobytes()); p.stdin.close()
    for t in range(0,steps+1,every):
        buf=p.stdout.read(3*M*4)
        if len(buf)<3*M*4: break
        yield t,np.frombuffer(buf,dtype='<f4').reshape(3,N,N,N).astype(np.float64)
    p.wait()

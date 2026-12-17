"""Deterministic finite checks of the forward-only spectral reduction.

Run from the repository root: python -B verification/check_results.py
The numerical checks support the identities in science/; they do not prove
asymptotic query bounds, optimality, or a compiled hardware implementation.
No inverse or controlled oracle is used in the simulated query circuits.
"""
import itertools, math
import numpy as np

rng = np.random.default_rng(17122026)

def sign(perm):
    return (-1)**sum(x > y for i, x in enumerate(perm) for y in perm[i+1:])

def exterior(d):
    a = np.zeros((d,)*d, dtype=complex)
    for p in itertools.permutations(range(d)):
        a[p] = sign(p)/math.sqrt(math.factorial(d))
    return a

def insertion(d):
    amps={(0,): 1.}
    for k in range(2,d+1):
        out={}
        for p,a in amps.items():
            for j in range(k):
                r=list(p)+[k-1]
                r[j],r[-1]=r[-1],r[j]
                assert r.index(k-1)==j # erase index using data
                assert tuple(r) not in out
                out[tuple(r)]=a*(1 if j==k-1 else -1)/math.sqrt(k)
        amps=out
    a=np.zeros((d,)*d, complex)
    for p,v in amps.items(): a[p]=v
    return a

def haar(d):
    z=rng.normal(size=(d,d))+1j*rng.normal(size=(d,d))
    q,r=np.linalg.qr(z)
    return q@np.diag(np.diag(r)/np.abs(np.diag(r)))

def gate_on_axis(state, u, axis):
    return np.moveaxis(np.tensordot(u,state,axes=(1,axis)),0,axis)

def routed_call(state,u):
    # state shape (index, workspace, slot0,...,slot[d-1]).
    # In the index=j branch, swap slot j to port slot0, call U, swap back.
    out=np.empty_like(state)
    for j in range(len(u)):
        branch=np.swapaxes(state[j],1,1+j)
        branch=gate_on_axis(branch,u,1)
        out[j]=np.swapaxes(branch,1,1+j)
    return out

def emulate_reduction(d, depth=4, phases=None):
    v=haar(d)
    if phases is None:
        phases=rng.uniform(-np.pi,np.pi,d)
    lamb=np.exp(1j*np.asarray(phases)); u=(v*lamb)@v.conj().T
    w=2; a=exterior(d)
    work=rng.normal(size=(d,w))+1j*rng.normal(size=(d,w));work/=np.linalg.norm(work)
    state=np.multiply.outer(work,a)
    steps=[haar(d*w) for _ in range(depth)]
    for g in steps:
        state=(g@state.reshape(d*w,-1)).reshape((d,w)+(d,)*d)
        state=routed_call(state,u)
    g=state.reshape(d*w,-1); actual=g@g.conj().T
    predicted=np.zeros_like(actual)
    for p in itertools.permutations(range(d)):
        b=work.copy()
        for g in steps:
            b=(g@b.ravel()).reshape(d,w)
            b=lamb[list(p),None]*b
        predicted+=np.outer(b.ravel(),b.ravel().conj())/math.factorial(d)
    return np.max(np.abs(actual-predicted))

def phase_law(phi,L,N):
    t=np.arange(L+1)
    alpha=np.sqrt(2/(L+2))*np.sin((t+1)*np.pi/(L+2))
    grid=2*np.pi*np.arange(N)/N
    prob=np.abs(np.exp(1j*np.outer(phi-grid,t))@alpha)**2/N
    return grid,prob

def verify_moment(phi,L):
    N=1<<int(math.ceil(math.log2(L+2)))
    grid,prob=phase_law(phi,L,N);c=np.cos(np.pi/(L+2))
    return max(abs(prob.sum()-1),abs(prob@np.exp(1j*grid)-c*np.exp(1j*phi)),abs(prob@(np.abs(np.exp(1j*grid)/c-np.exp(1j*phi))**2)-np.tan(np.pi/(L+2))**2))

def verify_joint(d,L,phases=None):
    # Actual circuit: append independent clock registers, route each forward
    # call via controlled swaps to either fixed ref or target, apply inverse QFT.
    N=1<<int(math.ceil(math.log2(L+2)))
    if phases is None:
        phases=rng.uniform(-np.pi,np.pi,d)
    phases=np.asarray(phases)
    v=haar(d);u=(v*np.exp(1j*phases))@v.conj().T
    alpha=np.zeros(N);t=np.arange(L+1)
    alpha[t]=np.sqrt(2/(L+2))*np.sin((t+1)*np.pi/(L+2))
    state=exterior(d)
    for j in range(1,d):
        state=np.multiply.outer(alpha,state) # current clock first
        for k in range(1,L+1):
            nxt=np.empty_like(state)
            for tt in range(N):
                slot=j if tt>=k else 0
                # earlier j-1 clock registers follow current clock
                port=(j-1)
                branch=np.swapaxes(state[tt],port,port+slot)
                branch=gate_on_axis(branch,u,port)
                nxt[tt]=np.swapaxes(branch,port,port+slot)
            state=nxt
        state=np.fft.fft(state,axis=0)/np.sqrt(N)
    P=np.sum(np.abs(state)**2,axis=tuple(range(d-1,2*d-1)))
    expected=np.zeros_like(P)
    for p in itertools.permutations(range(d)):
        q=1.
        for j in range(1,d):
            grid,prob=phase_law(phases[p[j]]-phases[p[0]],L,N)
            q=np.multiply.outer(prob,q)
        expected+=q/math.factorial(d)
    # conditional MSE by exact enumeration of independent clock probabilities
    mse=0.;modulus_mse=0.;c=np.cos(np.pi/(L+2));mean=np.mean(np.exp(1j*phases))
    for p in itertools.permutations(range(d)):
        q=1.
        for j in range(1,d):
            grid,prob=phase_law(phases[p[j]]-phases[p[0]],L,N)
            q=np.multiply.outer(prob,q)
        for outcome in itertools.product(range(N),repeat=d-1):
            z=(1+sum(np.exp(1j*grid[x])/c for x in outcome))/d
            weight=q[outcome]/math.factorial(d)
            mse+=weight*abs(z-np.exp(-1j*phases[p[0]])*mean)**2
            m_err=abs(np.clip(abs(z), 0, 1)-abs(mean))
            modulus_mse+=weight*m_err**2
            assert m_err <= abs(z-np.exp(-1j*phases[p[0]])*mean)+1e-12
    target=(d-1)/d**2*np.tan(np.pi/(L+2))**2
    assert modulus_mse <= target + 1e-12
    return max(np.max(abs(P-expected)),abs(P.sum()-1),abs(mse-target)),mse,target,modulus_mse,P

def adaptive_reduction(d, phases):
    """A measurement between oracle calls; verify each subnormalized branch."""
    v=haar(d);lamb=np.exp(1j*np.asarray(phases));u=(v*lamb)@v.conj().T
    a=exterior(d); w=2
    work=rng.normal(size=(d,w))+1j*rng.normal(size=(d,w))
    work/=np.linalg.norm(work)
    pre=haar(d*w); post=[haar(d*w) for _ in range(w)]
    # First work gate, forward routed query, and computational basis workspace
    # measurement. Use outcome h to select a new work gate and a second query.
    state0=np.multiply.outer(work,a)
    state0=(pre@state0.reshape(d*w,-1)).reshape((d,w)+(d,)*d)
    state0=routed_call(state0,u)
    maxerr=0.;total=0.
    for h in range(w):
        masked=np.zeros_like(state0);masked[:,h]=state0[:,h]
        state=(post[h]@masked.reshape(d*w,-1)).reshape((d,w)+(d,)*d)
        state=routed_call(state,u)
        x=state.reshape(d*w,-1); actual=x@x.conj().T
        expected=np.zeros_like(actual)
        for p in itertools.permutations(range(d)):
            x=(pre@work.ravel()).reshape(d,w)*lamb[list(p),None]
            masked_x=np.zeros_like(x);masked_x[:,h]=x[:,h]
            x=(post[h]@masked_x.ravel()).reshape(d,w)*lamb[list(p),None]
            expected+=np.outer(x.ravel(),x.ravel().conj())/math.factorial(d)
        total+=np.trace(actual).real
        maxerr=max(maxerr, np.max(abs(actual-expected)))
    return max(maxerr,abs(total-1))


def coarse_choi(d, phases):
    """Ordinary U on one Choi half, test return to the known Choi state."""
    v=haar(d);u=(v*np.exp(1j*np.asarray(phases)))@v.conj().T
    phi=np.eye(d,dtype=complex)/np.sqrt(d)
    after=gate_on_axis(phi,u,0)
    p=abs(np.vdot(phi,after))**2
    return abs(p-abs(np.trace(u)/d)**2)


def binomial_mse(m,p):
    if p==0 or p==1:
        return 0.
    return math.fsum(math.comb(m,k)*p**k*(1-p)**(m-k)
                     *(math.sqrt(k/m)-math.sqrt(p))**2 for k in range(m+1))


def verify_precision_constants():
    """Check the finite budgets, not a proof of their asymptotic scaling."""
    from math import ceil, pi, sqrt, tan
    fine_count=coarse_count=0
    for d in (2,3,5,17,64,1024,2**20):
        for eps in (0.9,0.5,0.1,0.03,0.001,1e-6):
            if eps*sqrt(d)<=1:
                L=max(1,ceil(8*pi/(eps*sqrt(d))))
                risk=(d-1)/d**2*tan(pi/(L+2))**2
                assert risk <= eps**2/16+1e-30
                # d−1 pair-clocks, exactly L ordinary queries per clock.
                assert (d-1)*L <= (8*pi+1)*sqrt(d)/eps
                fine_count+=1
            else:
                m=ceil(16/eps**2)
                assert 1/m <= eps**2/16
                assert m<=17/eps**2
                coarse_count+=1
    # Raw failure ≤1/4, extra TV error ≤1/12.
    assert abs(1-.25-1/12 - 2/3) < 1e-15
    return fine_count,coarse_count


def main():
    tolv=1e-12
    # 1. Exterior state amplitudes, norm, and determinant covariance.
    for d in range(2,6):
        a=exterior(d); err=np.max(abs(insertion(d)-a));v=haar(d);b=a.copy()
        assert abs(np.vdot(a,a)-1) < tolv
        for ax in range(d): b=gate_on_axis(b,v,ax)
        cov=np.max(abs(b-np.linalg.det(v)*a))
        print(f'd={d} insertion={err:.2e} exterior covariance={cov:.2e}')
        assert max(err,cov)<tolv
    # 2. General routed-oracle reduction, including repeated eigenvalues.
    for d in range(2,5):
        for label,phases in [('distinct',np.linspace(-1,1,d)),
                             ('degenerate',np.arange(d)%2),
                             ('scalar',np.full(d,0.72))]:
            x=emulate_reduction(d,phases=phases)
            print(f'd={d} {label} four-query hidden-basis reduction={x:.2e}')
            assert x<tolv
    # 3. Adaptive branch distributions, not only nonadaptive circuits.
    for d in range(2,5):
        x=adaptive_reduction(d,np.arange(d)%2)
        print(f'd={d} adaptive subnormalized branch discrepancy={x:.2e}')
        assert x<tolv
    # 4. Exact first moment, normalization and variance of the sine clock.
    x=max(verify_moment(phi,L) for L in (1,2,3,4,7,15,25)
          for phi in rng.uniform(-np.pi,np.pi,20))
    print('140 phase moment/variance cases, max error:',x);assert x<tolv
    # Negative control: L+1 grid points cause a wraparound contribution.
    L=3; phi=0.37
    grid,prob=phase_law(phi,L,L+1)
    wrong=abs(prob@np.exp(1j*grid)-np.cos(np.pi/(L+2))*np.exp(1j*phi))
    assert wrong>0.01
    print(f'grid-aliasing negative control: first-moment error={wrong:.6f}')
    # 5. Full joint law and exact complex estimator MSE; modulus clipping.
    cases=[(2,1,None),(2,4,None),(3,2,None),(3,4,None),(4,2,None),
           (3,2,[0,0,np.pi]),(3,2,[0.7]*3)]
    for d,L,phases in cases:
        x,m,t,mm,_=verify_joint(d,L,phases)
        print(f'd={d} L={L} joint discrepancy={x:.2e}, '
              f'complex MSE={m:.12f}, exact={t:.12f}, clipped modulus MSE={mm:.12f}')
        assert x<tolv
    # Stable under a global eigenphase shift (possibly even a new eigenbasis).
    _,_,_,_,a=verify_joint(3,2,[0,0,np.pi])
    _,_,_,_,b=verify_joint(3,2,np.array([0,0,np.pi])+0.93)
    err=np.max(abs(a-b)); assert err<tolv
    print(f'global-eigenphase-shift joint discrepancy={err:.2e}')
    # 6. Coarse branch: exact return probability and binomial square-root risk.
    for d in range(2,5):
        x=max(coarse_choi(d,phases) for phases in (np.linspace(-1,1,d), np.zeros(d),
                                                  2*np.pi*np.arange(d)/d))
        print(f'd={d} Choi return probability max error={x:.2e}')
        assert x<tolv
    bcount=0
    for m in (1,2,5,20,64):
        for p in (0.,1e-8,1e-4,0.01,0.25,0.5,0.99,1.):
            risk=binomial_mse(m,p)
            assert risk<=((1-p)/m if p>0 else 0)+tolv
            bcount+=1
    print(f'{bcount} binomial square-root risk checks passed')
    # 7. Resource/precision constants.
    f,c=verify_precision_constants()
    print(f'{f} fine and {c} coarse query/precision budget checks passed')
    print('ALL FINITE CHECKS PASSED')


if __name__=='__main__':
    main()

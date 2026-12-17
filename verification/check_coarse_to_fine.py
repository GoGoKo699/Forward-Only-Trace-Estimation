"""Finite checks for the adaptive coarse-to-fine spectral correction.

See science/COARSE_TO_FINE.md. This checks signed routing, adaptive branch
laws, circular robustness, digit arithmetic, and deterministic query budgets.
It is not an execution benchmark or an asymptotic proof.
"""
import itertools
import math
import numpy as np

from check_results import exterior, gate_on_axis, haar, phase_law

rng = np.random.default_rng(18012026)
TOL = 1e-12


def wrap(x):
    return (np.asarray(x) + np.pi) % (2*np.pi) - np.pi


def circular_estimate(samples, eta):
    """The confidence-amplification selection rule (any qualifying sample)."""
    for v in samples:
        if np.count_nonzero(np.abs(wrap(samples-v)) <= 2*eta/3 + 1e-14) > len(samples)/2:
            return v
    return samples[0]


def signed_clock(data, u, q, coarse, L):
    """Actual unconditional-U routing, known compensation, then Fourier readout.

    data may have subunit norm (an earlier measurement branch). For positive
    signs the reference is the inactive route; for negative signs the target
    is the inactive route. Each nonzero digit uses one forward U per step.
    """
    d = len(u)
    M = 1 << math.ceil(math.log2(L+2))
    ts = np.arange(L+1)
    alpha = np.zeros(M)
    alpha[ts] = np.sqrt(2/(L+2))*np.sin((ts+1)*np.pi/(L+2))
    state = np.multiply.outer(alpha, data)
    for k in range(1, L+1):
        for j in range(1, d):
            if q[j] == 0:
                continue
            nxt = np.empty_like(state)
            for t in range(M):
                active = t >= k
                slot = j if (active == (q[j] == 1)) else 0
                branch = np.swapaxes(state[t], 0, slot)
                branch = gate_on_axis(branch, u, 0)
                nxt[t] = np.swapaxes(branch, 0, slot)
            state = nxt
    correction = np.exp(-1j*np.arange(M)*np.dot(q,coarse))
    state *= correction.reshape((M,)+(1,)*d)
    return np.fft.fft(state,axis=0)/np.sqrt(M)


def signed_law(d, phases, q, coarse, L):
    """Compare a genuine signed forward-routing circuit with permutation law."""
    v = haar(d)
    u = (v*np.exp(1j*np.array(phases))) @ v.conj().T
    clock = signed_clock(exterior(d), u, q, coarse, L)
    M=len(clock)
    actual=np.sum(abs(clock)**2,axis=tuple(range(1,d+1)))
    expected=np.zeros(M)
    for p in itertools.permutations(range(d)):
        rel = np.array(phases)[list(p)]-phases[p[0]]
        _,prob=phase_law(np.dot(q,rel-coarse),L,M)
        expected += prob/math.factorial(d)
    return max(np.max(abs(actual-expected)),abs(actual.sum()-1))


def adaptive_signed_law(phases):
    """Measure a coarse clock; its observed outcome controls the next signed sum.

    Compare the whole observed (coarse, correction) joint probability, not a
    falsely uniform ensemble of permutations after the first outcome.
    """
    d=len(phases); L=2
    M=1 << math.ceil(math.log2(L+2))
    v=haar(d);u=(v*np.exp(1j*np.array(phases)))@v.conj().T
    coarse_q=np.array([0,1,0])
    coarse=np.zeros(d)
    first=signed_clock(exterior(d),u,coarse_q,coarse,L)
    actual=np.zeros((M,M));expected=np.zeros_like(actual)
    for y in range(M):
        # Keep the unnormalized conditional data state produced by measurement.
        coarse[1]=2*np.pi*y/M
        # Choice of signs is a known, data-dependent classical feedforward rule.
        q=np.array([0,1 if y%2==0 else -1,-1])
        second=signed_clock(first[y],u,q,coarse,L)
        actual[y]=np.sum(abs(second)**2,axis=tuple(range(1,d+1)))
        for p in itertools.permutations(range(d)):
            rel=np.array(phases)[list(p)]-phases[p[0]]
            _,p0=phase_law(rel[1],L,M)
            _,p1=phase_law(np.dot(q,rel-coarse),L,M)
            expected[y]+=p0[y]*p1/math.factorial(d)
    return max(np.max(abs(actual-expected)),abs(actual.sum()-1))


def digitize(weight,B):
    """Signed dyadic truncation (including exactly +/-1 via digit zero)."""
    sign=-1 if weight<0 else 1
    ticks=int(math.floor(abs(weight)*(1<<B)))
    return np.array([sign*((ticks >> (B-ell)) & 1) for ell in range(B+1)])


def check_arithmetic(d,eps):
    delta=math.sqrt(eps/8)
    B=max(1,math.ceil(math.log2(32*delta/eps)))
    G=math.floor(1/(4*delta))
    assert G>=1
    # Coarse estimates may straddle the principal cut. The theorem's residual
    # exists only modulo 2pi; the algorithm never needs its individual value.
    coarse=rng.uniform(-np.pi,np.pi,d)
    coarse[0]=0
    residual=rng.uniform(-delta,delta,d)
    residual[0]=0
    coarse[-1]=np.pi-0.01*delta
    residual[-1]=0.95*delta
    true=np.mean(np.exp(1j*wrap(coarse+residual)))
    s0=np.mean(np.exp(1j*coarse))
    s1=np.mean(1j*np.exp(1j*coarse)*residual)
    assert abs(true-s0-s1)<=eps/16+TOL
    digit_weights=2.**(-np.arange(B+1))
    estimates=[]
    for w in (-np.sin(coarse),np.cos(coarse)):
        # Simulate finite coefficient arithmetic within the promised 2^(-B).
        # Use a half-grid rational approximation, followed by actual truncation.
        w_rational=np.clip(np.round(w*(1<<(B+1)))/(1<<(B+1)), -1, 1)
        assert np.max(abs(w_rational-w)) <= 2.**(-B)+TOL
        q=np.stack([digitize(x,B) for x in w_rational])
        w_approx=q@digit_weights
        assert np.max(abs(w_approx-w)) <= 2.**(1-B)+TOL
        assert abs(np.mean((w_approx-w)*residual)) <= eps/16+TOL
        est=0.
        for lo in range(1,d,G):
            hi=min(d,lo+G); h=hi-lo
            eta=h*eps/32
            assert eta<.25
            # Test nonzero digit blocks; all-zero digit blocks are skipped.
            for ell,weight in enumerate(digit_weights):
                q_block=q[lo:hi,ell]
                phase=float(q_block@residual[lo:hi])
                assert abs(phase)<=.25+TOL
                if np.any(q_block):
                    # A successful circular estimate may have any error within eta.
                    measured=float(wrap(phase+rng.uniform(-eta,eta)))
                    assert abs(measured-phase)<=eta+TOL
                else:
                    measured=0.
                est += weight*measured/d
        assert abs(est-np.mean(w*residual))<=eps/8+TOL
        estimates.append(est)
    estimate=s0+estimates[0]+1j*estimates[1]
    # Allow maximal magnitudes of the stated arithmetic-error budgets.
    estimate += eps/16*np.exp(1j*rng.uniform(-np.pi,np.pi))
    answer=np.clip(abs(estimate)+rng.choice([-1,1])*eps/16,0.,1.)
    assert abs(answer-abs(true)) <= eps/2+TOL
    return abs(answer-abs(true))/eps


def shots(p):
    """Explicit Hoeffding-safe confidence repetition count."""
    return math.ceil(32/9*math.log(1/p))+1


def query_budget(d,eps):
    """Check finite deterministic counts for the proof's branch parameters."""
    delta=math.sqrt(eps/8);G=math.floor(1/(4*delta))
    B=max(1,math.ceil(math.log2(32*delta/eps)))
    P=math.ceil((d-1)/G)
    K=2*P*(B+1)
    L0=math.ceil(16*math.pi**2/delta)
    coarse=(d-1)*L0*shots(1/(24*d))
    corrections=0
    # Evaluate exact full and final block counts without looping over d slots.
    full,remainder=divmod(d-1,G)
    for multiplicity,h in [(full,G),(int(bool(remainder)),remainder)]:
        if h:
            L=math.ceil(16*math.pi**2/(h*eps/32))
            corrections += multiplicity*2*(B+1)*h*L*shots(1/(24*K))
            assert h*L <= (512*math.pi**2+1)/eps
    assert P<=1+8*d*delta
    assert (d-1)/(24*d)+K/(24*K) <= 1/12
    # Check a conservative absolute constant for the asymptotic expression.
    bound=(d/math.sqrt(eps)+1/eps)*math.log(2*d/eps)**2
    assert coarse+corrections<=1e6*bound
    return coarse,corrections


def main():
    # Circular confidence selector near both ends of the principal interval.
    cases=0
    for eta in (.005,.05,.2,.9):
        for true in (-np.pi+.002,np.pi-.002,0.1,2.3):
            for _ in range(12):
                good=wrap(true+rng.uniform(-eta/3,eta/3,7))
                bad=rng.uniform(-np.pi,np.pi,6)
                samples=rng.permutation(np.concatenate([good,bad]))
                estimate=circular_estimate(samples,eta)
                assert abs(wrap(estimate-true)) <= eta+TOL
                cases+=1
    print(f'{cases} circular majority-selection cases passed')

    checks=[(3,[0,.7,-1.2],[0,1,-1],[0,.6,-1.1]),
            (4,[.2,.2,-1,2],[0,1,0,-1],[0,.1,0,-.3]),
            (3,[.9]*3,[0,-1,1],[0,.8,-.4])]
    for d,phases,q,coarse in checks:
        err=signed_law(d,phases,np.array(q),np.array(coarse),3)
        assert err<TOL
        print(f'd={d} signed forward-routing law discrepancy={err:.2e}')
    for phases in ([.1,1.,-2.],[.3,.3,-1.]):
        err=adaptive_signed_law(phases)
        assert err<TOL
        print(f'adaptive signed-block joint-record discrepancy={err:.2e}')

    ratios=[check_arithmetic(d,eps) for d in (2,3,4,13,37,100)
            for eps in (1/16,.01,1e-4,1e-6) for _ in range(4)]
    print(f'{len(ratios)} bounded-residual arithmetic cases passed; '
          f'max actual error/epsilon={max(ratios):.6f}')
    budget_cases=0
    for d in (2,3,17,64,1000,2**20):
        for eps in (1/16,1e-3,1e-6,1e-10):
            query_budget(d,eps)
            budget_cases+=1
    print(f'{budget_cases} finite worst-case budget cases passed')
    print('ALL COARSE-TO-FINE FINITE CHECKS PASSED')


if __name__=='__main__':
    main()

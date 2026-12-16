"""Numerical checks for the TCGS–SEQUENTION results in version 4.

Run with Python 3, NumPy and SciPy. All examples are constructed.
Theorems 1–3 concern model restrictions and statistical decisions.
"""
from math import pi, sqrt
import numpy as np
from numpy.linalg import norm
from scipy.integrate import quad
from scipy.optimize import linprog
from scipy.stats import chi2, f

if not __debug__:
    raise RuntimeError("Enable assertions when running this script.")


def check(x, y, tol=2e-11):
    np.testing.assert_allclose(x, y, rtol=tol, atol=tol)


def centered_diff(fun, x, h=1e-5):
    return (fun(x + h) - fun(x - h)) / (2 * h)


def projection(g):
    return np.outer(g, g.conj()) / np.vdot(g, g).real


def measures(d, g):
    p = projection(g)
    A, R = norm(p @ d), norm(d - p @ d)
    gram = sum(abs(g[i]*d[j]-g[j]*d[i])**2
               for i in range(len(g)) for j in range(i+1, len(g)))
    check(R**2, gram/norm(g)**2)
    return A, R


# The binding and spectral examples use normalized units hbar=c=1.
c = hbar = 1.0
m1, m2, Eb = 4.0, 7.0, 0.8
targets = np.array([m1+m2, m1+m2-Eb/c**2])
mid = targets.mean()
check(max(abs(targets-mid)), Eb/(2*c**2))
check(max(abs(targets-targets[0])), Eb/c**2)
Wb, W1, W2 = (targets[1]*c/hbar, m1*c/hbar, m2*c/hbar)
check(Wb-W1-W2, -Eb/(hbar*c))
# A second presentation halves both C and L, keeping C/L constant.
C0, L0 = W1 * 3, 3.0
C1, L1 = C0/2, L0/2
check(C0*L1-C1*L0, 0)
check(C0/L0, C1/L1)
check((C0*2)/((2*W2)*L0), m1/m2)
for distance in [0.0, 0.1, 0.3, 1.0]:
    slope_cap = 2.0
    gap = min(abs(np.diff(targets)[0]), slope_cap*distance)
    pred = mid + np.array([gap, -gap])/2
    check(max(abs(targets-pred)), max(0, Eb-slope_cap*distance)/2)
print(f"Binding: minimax error {max(abs(targets-mid)):.6f}, signed W difference {Wb-W1-W2:.6f}")

# Theorem 1. Repeated and nearby records with conflicting real targets.
# Compute the sharp error both by the envelope and by linear programming.
records = np.array([[0., 0.], [0., 0.], [0.1, 0.], [0.2, 0.3], [0.7, -0.1]])
values = np.array([11., 10.2, 8., 12., 11.5])
dist = norm(records[:,None,:]-records[None,:,:], axis=2)
m = len(values)
single = np.eye(m)
for cap in (0., 1., 2., 8., 50.):
    eps = max(0., (np.abs(values[:,None]-values[None,:])-cap*dist).max()/2)
    env = (values[None,:]-eps-cap*dist).max(axis=1)
    assert np.all(np.abs(env[:,None]-env[None,:]) <= cap*dist+1e-11)
    check(max(abs(values-env)), eps)
    # Variables are the predictions at each input and the maximum residual.
    # The zero distance between duplicated records forces equal predictions.
    B = np.vstack([np.column_stack((single,-np.ones(m))),
                   np.column_stack((-single,-np.ones(m))),
                   np.column_stack(((single[:,None,:]-single[None,:,:]).reshape(m*m,m),
                                    np.zeros(m*m)))])
    rhs = np.r_[values, -values, cap*dist.ravel()]
    fit = linprog(np.r_[np.zeros(m),1.], A_ub=B, b_ub=rhs,
                  bounds=[(None,None)]*m+[(0.,None)], method='highs')
    assert fit.success
    check(fit.fun,eps,1e-8)
    print(f"Lipschitz cap {cap:4.1f}: minimax error {eps:.8f}, LP and envelope agree")

# Table 6. The common scale is fixed on the first transition only.
releases = np.array([Eb, 1.2])
for row, expected in [([0.4, 0.6], 1.2), ([0.4, 0.4], 0.8), ([0., 0.], 0.)]:
    QA, QB = row
    det = releases[0]*QB - releases[1]*QA
    possible = min(row) > 0 and abs(det) < 1e-12
    if QA > 0:
        gain = releases[0]/(hbar*c*QA)
        check(gain, 2.)
        pred = gain*hbar*c*QB
        check(det/QA, pred-releases[1])
    else:
        check(det, 0.)
        assert QB == 0.
        pred = 0.
    check(pred, expected)
    assert possible == (abs(pred-releases[1]) < 1.e-12)
    print(f"Binding contrasts {QA:.1f}, {QB:.1f}: second release {pred:.1f}, compatible={possible}")
check(releases/0.4, [2., 3.])

# The full interval of possible marked-event forces at fixed rates.
rates = np.array([1., 3.])
momenta = np.array([2., 0.5])
limit = rates@momenta
for force in np.linspace(-limit, limit, 19):
    w = (1+force/limit)/2
    assert 0 <= w <= 1
    check((rates*momenta*(2*w-1)).sum(), force)
print(f"Marked transfers: force interval [{-limit:.6f}, {limit:.6f}]")

# Two pressure formulas, including the cosmic term. Use l_P = m_P = 1 too.
a_H = 0.4
theta = 2*c*c/a_H
acc = np.array([2.0, 5.0])
for denom, kappa in [(4, 2/pi), (8, 4/pi)]:
    C = pi**3/(3*denom)
    for a in acc:
        # Source angular convention, before angular integration.
        integral = quad(lambda z: np.cos(z)/(4*theta)
                        - a*np.cos(z)**2/(denom*c*c), 0, pi/2)[0]
        force = 2*pi*(2*pi*hbar*c)/3*integral
        check(force, -C*(a-kappa*a_H))
        check(force+C*a, pi**2*a_H/6)
    det = np.linalg.det(np.column_stack((acc-kappa*a_H, acc-a_H)))
    check(det, (kappa-1)*a_H*(acc[0]-acc[1]))
    assert abs(det) > 0.01
    print(f"Angular denominator {denom}: slope {-C:.9f}, shape determinant {det:.9f}")
for a in acc:
    X1, X2 = theta/2, c*c/a
    check((hbar/(2*X1)-hbar/(2*X2))/(1/(2*c)), -(a-a_H))
    dm = hbar/c*(1/X1-1/X2)
    check(m1*c*c+hbar*c/X1, (m1+dm)*c*c+hbar*c/X2)
    check(dm, -(a-a_H)*hbar/c**3)
    beta = 0.2
    wavelength = 4*pi*pi*beta*c*c/a
    m_wave = (2*pi*hbar*c/wavelength)/c**2
    check(2*pi*beta*m_wave*(1-a_H/a), -dm)
print("Mass balance and spectral substitution: opposite signed differences verified.")

# Independent solves of the internal coordinate and the resulting drive force.
mu = 1.75


def driven(M, b, w):
    k = mu*(4+b)
    acceleration = 1.
    displacement = -acceleration/w**2
    [y] = np.linalg.solve([[k-mu*w*w]], [k*displacement])
    return (M-mu)-k*(y-displacement)/acceleration


for w in [0.5, 1., 2.5]:
    b, M = 0.5, 6.0
    H = driven(M, b, w)
    check(H, M+mu*w*w/(4+b-w*w))
    H_b = centered_diff(lambda b: driven(M, b, w), b)
    check(H_b, -mu*w*w/(4+b-w*w)**2, 2e-8)
    # M(e,b)=M0+e+0.3b in normalized units, so the control also shifts mass.
    x = np.array([0.2, b])
    def readout(x):
        e1, b1 = x
        m = M+e1+0.3*b1
        return np.array([m, driven(m,b1,w)])
    jac = np.column_stack([centered_diff(lambda a: readout(x+a*direction), 0.)
                           for direction in np.eye(2)])
    check(np.linalg.det(jac), H_b, 2e-8)
    assert np.linalg.matrix_rank(jac) == 2
    print(f"Drive frequency {w:.2f}: sector-preserving derivative {H_b:.8f}, rank 2")
assert np.linalg.matrix_rank([[1.,0.3],[1.,0.3]]) == 1

# A raw rank-one change disappears once the known mechanical term is subtracted.
g0 = np.arange(1.,5.)
for w in [0.5, 1., 1.5]:
    raw = g0*w**2*(1/(5-w*w)-1/(4-w*w))
    known = g0*(5/(5-w*w)-4/(4-w*w))
    check(raw, known)
    check(measures(raw,g0)[1],0)
    check(norm(raw-known),0)

# Self-force sign and the average power over a periodic trajectory.
phase = 2*pi*np.arange(1200)/1200
w, gamma, mass = 2.3, 0.04, 6.0
vel = np.cos(phase)
accel = -w*np.sin(phase)
jerk = -w**2*np.cos(phase)
drive = mass*accel-gamma*jerk
check(np.mean((drive-mass*accel)*vel), gamma*np.mean(accel**2))
check((drive@np.exp(1j*phase))/(accel@np.exp(1j*phase)), mass+1j*w*gamma)
print("Self-force: drive phase and mean radiated power agree.")

# Norms in the frozen physical metric. Eight real coordinates.
g = np.ones(4, dtype=complex)
u = g/2
v = np.array([1.,-1.,1.,-1.])/2
q = 0.1*sqrt(chi2.ppf(0.95,8))
assert round(q,3) == 0.394
print(f"95% simultaneous radius (8 real components): {q:.9f}")
for name, d, expected in [
    ("aligned",5*u+0.2*v,(True, False)),
    ("off-axis",0.2*u+5*v,(False, True)),
    ("silent",0*u,(False, False))]:
    A, R = measures(d,g)
    accept = bool(A-q>2 and R+q<1)
    exclude = bool(R-q>1)
    assert (accept,exclude)==expected
    print(f"{name:9s}: A={A:.3f}, R={R:.3f}, passes={accept}, excludes={exclude}")

# The fixed-map shared model has a single complex amplitude.
# This count holds independently of how many observations estimate each response.
for j in range(2, 7):
    gains = np.exp(1j*np.arange(j)) * np.arange(1.,j+1)
    real_map = np.block([[gains.real[:,None], -gains.imag[:,None]],
                         [gains.imag[:,None],  gains.real[:,None]]])
    capacity = np.linalg.matrix_rank(real_map)/(2*j)
    check(capacity,1/j)
    assert (capacity <= 0.25) == (j >= 4)

# Section 12.4. Anisotropic confidence ellipsoid in real/imaginary coordinates.
P4 = projection(g)
P = np.block([[P4.real,-P4.imag],[P4.imag,P4.real]])
Q = np.eye(8)-P
check(P@P,P)
check(P@Q,np.zeros((8,8)))
check(np.linalg.matrix_rank(P),2)
V = 0.09*P+0.01*Q
tau = sqrt(chi2.ppf(0.95,8))
ur = np.r_[u.real,u.imag]
vr = np.r_[v.real,v.imag]
d_obs = 5*ur+0.2*vr
def projected_radius(L):
    return tau*sqrt(np.linalg.eigvalsh(L@V@L.T)[-1])
qP, qQ = projected_radius(P), projected_radius(Q)
common = projected_radius(np.eye(8))
check([qP,qQ,common],[0.3*tau,0.1*tau,0.3*tau])
low = norm(P@d_obs)-qP
high = norm(Q@d_obs)+qQ
coarse = norm(Q@d_obs)+common
# The two endpoints individually saturate the original Mahalanobis inequality.
signal_shift, residual_shift = -qP*ur, qQ*vr
for shift in (signal_shift,residual_shift):
    check(shift@np.linalg.solve(V,shift),tau**2)
check(norm(P@(d_obs+signal_shift)),low)
check(norm(Q@(d_obs+residual_shift)),high)
assert low > 2 and high < 1 < coarse
assert [round(x,3) for x in (low,high,coarse)] == [3.819,0.594,1.381]
print(f"Ellipsoid: signal minimum {low:.9f}, residual maximum {high:.9f}")
print(f"Common radius: residual upper bound {coarse:.9f}, inconclusive")

# An independent deterministic grid with complex gains and gain perturbations.
for theta in np.linspace(0.0, 2*pi, 37):
    a = np.exp(1j*theta)
    ghat = np.array([1., a, 2*a, -1j])
    dhat = np.array([1.+1j, a+2., a**2, 2j])
    gt = ghat+0.03*np.array([a,a**2,1.,1j])
    dt = dhat+0.02*np.array([-a,1j*a,1.,a**3])
    bound = norm(dhat-dt)+norm(dhat)*norm(ghat-gt)/norm(ghat)
    check(measures(dt,gt),measures(dt,gt*(0.8-1.2j)))
    assert max(abs(np.subtract(measures(dt,gt),measures(dhat,ghat)))) <= bound+1e-11
    A, R = measures(dt,gt)
    weights = abs(gt)/norm(gt)
    assert np.all(abs(dt)+1e-12 >= weights*A-np.sqrt(1-weights**2)*R)
    check(norm(projection(gt)-projection(ghat),2),
          norm((np.eye(4)-projection(gt))@ghat)/norm(ghat))
# Verify the p=1 Hotelling threshold reduces to the two-sided Student-t check.
from scipy.stats import t
n, p = 18, 1
cutoff = p*(n-1)/(n-p)*f.ppf(0.95,p,n-p)
check(cutoff, t.ppf(0.975,n-1)**2,1e-9)
print("Complex contrasts, gain perturbations and one-dimensional Hotelling limit verified.")
print("All constitutive checks passed.")

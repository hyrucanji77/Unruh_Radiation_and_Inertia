"""Checks for Appendix C of Version 4.4 of Does Unruh Radiation Generate Inertia?

No external inputs or fits enter the geometric predictions. The separate
benchmarks use published numbers only for comparison.

The cap geometry is quadrature-based. The logarithmic strain energy is
evaluated directly on unit normals. Assertions compare with closed forms.
Run with Python 3, NumPy and SciPy, leaving assertions enabled.
"""
from math import acos, asin, gamma, isclose, pi, sin, sqrt
import numpy as np
from scipy.integrate import quad
from scipy.optimize import minimize_scalar
from scipy.special import expit

def close(x, y, tol=2e-11):
    if not isclose(x, y, rel_tol=tol, abs_tol=tol):
        raise AssertionError((x, y, tol))

def volume(d):
    return pi**(d/2) / gamma(1+d/2)

def integral(fn, a, b):
    return quad(fn, a, b, epsabs=3e-13, epsrel=3e-13)[0]

def wall_density(y):
    s = expit(6*y)
    ds = 6*s*(1-s)
    # Two complementary profiles and the factor 1/2 in the energy.
    return 0.5*ds**2 + 18*s**2*(1-s)**2

def interface(d, x, radius=1.0, mutual_weight=1.0):
    """Equal caps at center offset x times cap radius, fixed volume each."""
    theta = acos(-x)
    b = volume(d-1)
    cap = b * integral(lambda t: sin(t)**d, 0, theta)
    a = radius * (volume(d)/cap)**(1/d)
    outer = (d-1)*b * a**(d-1)*integral(lambda t: sin(t)**(d-2), 0, theta)
    shared = b*(a*sqrt(1-x*x))**(d-1)
    return cap/volume(d), a, outer, shared, 2*outer+mutual_weight*shared

def normal_rule(d):
    """Squared components from normalized surface measure on S^2 or S^3."""
    x, wt = np.polynomial.legendre.leggauss(48)
    # s = n1^2 + n2^2. In d=3, n3 is uniform on [-1,1].
    s = (x+1)/2 if d == 4 else 1-x*x
    angle = np.arange(128)*2*pi/128
    n1sq = s[:, None]*np.cos(angle)**2
    n2sq = s[:, None]*np.sin(angle)**2
    def mean(values):
        return float((wt/2) @ values.mean(axis=1))
    def strain_energy(eta):
        return mean(np.sqrt(1+np.expm1(-2*eta)*n1sq+np.expm1(2*eta)*n2sq))
    second = mean(2*(n1sq+n2sq)-(n2sq-n1sq)**2)
    return strain_energy, second

def deformation_checks(d):
    H, K = normal_rule(d)
    close(H(0), 1)
    close(K, 4*(d+1)/(d*(d+2)))
    def D2(h):
        return (H(h)+H(-h)-2*H(0))/h**2
    h = 0.012
    # Successive extrapolations from finite work, independent of the analytic derivatives.
    def ext(t):
        return (4*D2(t/2)-D2(t))/3
    K_fd = (16*ext(h/2)-ext(h))/15
    close(K_fd, K, 2e-9)
    if d == 4:
        def fourth(t):
            return (H(2*t)+H(-2*t)-4*(H(t)+H(-t))+6*H(0))/t**4
        q = 0.035
        def ext4(t):
            return (4*fourth(t/2)-fourth(t))/3
        ratio = (16*ext4(q/2)-ext4(q))/(15*K)
        close(ratio, 17/20, 1e-6)
        print(f"  finite-work fourth/second derivative ratio = {ratio:.7f}")
    print(f"  curvature from finite work = {K_fd:.9f}, normal integral = {K:.10f}")
    return K

def check(d):
    print(f"Dimension {d}, R = 1, unit interface coefficient")
    S = d*volume(d)
    result = minimize_scalar(lambda x: interface(d,x)[-1], bounds=(0,1),
                             method='bounded', options={'xatol': 1e-13})
    if not result.success:
        raise AssertionError(result.message)
    close(result.x, 0.5, 1e-6)
    p,a,outer,shared,paired = interface(d,0.5)
    close(p, 2/3+3*sqrt(3)/(8*pi) if d==4 else 27/32)
    close(paired, result.fun)
    close(paired,2*S*p**(1/d))
    close(a*(outer+shared/2),d*volume(d))
    print(f"  cap optimizer x = {result.x:.6f}, p = {p:.12f}, a/R = {a:.12f}")
    print(f"  outer cap = {outer:.9f}, shared = {shared:.9f}, total = {paired:.9f}")
    K = deformation_checks(d)
    release = 2*S-paired
    ratio = release/(K*S)
    close(ratio,2*(1-p**(1/d))/K)
    scale = (2*S*2**(d-1)-interface(d,0.5,2)[-1])/release
    close(scale,2**(d-1))
    # Independently vary the bulk coefficient without changing any of the contrast.
    for bulk in (0,0.5,1,15):
        wi = bulk*volume(d)+S
        wb = 2*bulk*volume(d)+paired
        close(2*wi-wb,release)
    # Control: counting each body's full boundary cannot lower the energy.
    for x in np.linspace(0,1,101):
        if interface(d,x,mutual_weight=2)[-1]<2*S-1e-10:
            raise AssertionError("double counting control failed")
    close(interface(d,1,mutual_weight=2)[-1],2*S)
    print(f"  release = {release:.12f}, initial wall fraction = {release/(2*S):.12f}")
    print(f"  release/K = {ratio:.12f}, release at 2R / release at R = {scale:.6f}")

def fraction(d,x):
    if d == 4:
        return 0.5 + (asin(x)+x*sqrt(1-x*x)*(5-2*x*x)/3)/pi
    if d == 3:
        return (2+3*x-x**3)/4
    raise ValueError(d)

def weighted(d):
    """Compare direct minimization with the contact-angle and volume laws."""
    S = d*volume(d)
    k = normal_rule(d)[1]
    print(f"\nDimension {d}, weighted contacts")
    print("tau      x_min      a/R          release/K      wall fraction")
    for tau in (0., 0.25, 0.5, 1., 1.5, 1.75, 2.):
        def cost(x):
            return interface(d,x,mutual_weight=tau)[-1]
        fitted = minimize_scalar(cost, method='bounded', bounds=(0.,1.),
                                 options={'xatol':1e-13})
        if not fitted.success:
            raise AssertionError(fitted.message)
        x = min((fitted.x, 0., 1.),key=cost)
        # The exact endpoint is also included when roundoff masks contact.
        if tau in (0.,2.):
            close(cost(x),cost(tau/2))
            x=tau/2
        close(x,tau/2,2e-6)
        p,a,outer,shared,paired=interface(d,tau/2,mutual_weight=tau)
        close(p, fraction(d,tau/2))
        close(paired,cost(x))
        close(paired, 2*S/a)
        delta=1-1/a
        ratio=(2*S-cost(x))/(k*S)
        close(ratio, 2*delta/k)
        for A in (0.,0.5,2.5):
            # A is the dimensionless bulk coefficient. R=Gamma=c=1 at evaluation.
            def mass(R):
                return A*volume(d)*R**d+S*R**(d-1)
            h=1e-4
            slope=(np.log(mass(np.exp(h)))-np.log(mass(np.exp(-h))))/(2*h)
            sfrac=(2**d-mass(2)/mass(1))/2**(d-1)
            f=(2*mass(1)-(2*A*volume(d)+cost(x)))/(2*mass(1))
            close(f,delta*(d-slope),1e-9)
            close(f,delta*sfrac)
            close(k*S/mass(1),k*(d-slope),1e-9)
        coeff=(2-tau,tau,tau)
        for i,j,target in ((0,1,1),(0,2,1),(1,2,tau)):
            close((coeff[i]+coeff[j])*integral(wall_density,-10,10)/2,target)
        print(f"{tau:4.2f}  {x:10.6f}  {a:.9f}  {ratio:.12f}  {delta:.9f}")

def projection_and_variation():
    # Integrate the smooth column and the edge-singular wall by r = sin(t).
    V = 8*pi*integral(lambda t: sin(t)**2*np.cos(t)**2,0,pi/2)
    S = 8*pi*integral(lambda t: sin(t)**2,0,pi/2)
    close(V,volume(4))
    close(S,4*volume(4))
    # Second variation on S^3, Y = n1^2-n2^2, |grad_S Y|^2 = 4(s-Y^2).
    # s = n1^2+n2^2 is uniform, mean(Y^2 | s) = s^2/2.
    norm = integral(lambda s: s*s/2,0,1)
    grad = integral(lambda s: 4*(s-s*s/2),0,1)
    close(grad,8*norm)
    close(grad-3*norm,5/6)
    print(f"\nProjected bulk and wall at R=1: {V:.10f}, {S:.10f}")
    print(f"l=2 second variation: {grad-3*norm:.12f}")
    print("All geometric checks passed without binding or mass data.")

def comparisons():
    # These quantities do not enter the preceding predictions.
    # NIST CODATA 2022, bare rest energies [MeV], extensive listing pp. 5-6.
    from decimal import Decimal as Dec
    md,ma=Dec("1875.61294500"),Dec("3727.3794118")
    diff=2*md-ma
    f=float(diff/(2*md))
    delta=1-fraction(4,.5)**.25
    n_req=4-f/delta
    # Corning, industrial grade HPFS fused silica, p. 2, at 25 C.
    G,rho,c=31.4e9,2201,299792458
    k_el=4*G/(rho*c*c)
    close(f,delta*(4-n_req))
    print("\nIndependent comparisons only")
    print(f"Equal-wall release per kg of the combined initial mass: {delta*c*c:.6e} J")
    print(f"Two deuterons minus alpha: {diff:.7f} MeV")
    print(f"Fraction: {f:.12f}, required equal-wall slope: {n_req:.9f}")
    print(f"Fused silica elastic scale 4G/(rho c^2): {k_el:.6e}")
    print(f"Ratio of domain prediction at slope 3 to elastic scale: {(5/6)/k_el:.6e}")

if __name__ == '__main__':
    wall = integral(wall_density,-10,10)
    close(wall,1)
    print(f"Planar transition cost / Gamma = {wall:.12f}")
    check(4)
    check(3)
    weighted(4)
    weighted(3)
    projection_and_variation()
    comparisons()

import builtins

from sympy import Order

import pytearcat as pt
from pytearcat.tensor.tensor import tensor_series


def test_complete_after_order_terms_cancel():
    if not hasattr(builtins, "display"):
        builtins.display = lambda *args, **kwargs: None

    eta, x, y, z = pt.coords("eta,x,y,z")
    delta = pt.con("delta")
    pt.order(delta, 1)
    g = pt.metric(
        "ds2 = -(1+2*delta)*deta**2 + (1+2*delta)*dx**2"
        " + (1+2*delta)*dy**2 + (1+2*delta)*dz**2"
    )

    u = pt.ten("U", 1)
    u.assign([1, 0, 0, 0], "^")

    t1 = pt.ten("T1", 3)
    t1.assign((1 + delta) * u("^rho") * g("_mu,_nu"), "^rho,_mu,_nu")
    t1.simplify()

    t2 = pt.ten("T2", 3)
    t2.assign(t1("^rho,_mu,_nu") - t1("^rho,_nu,_mu"), "^rho,_mu,_nu")
    t2.simplify()

    # A zero metric component times an O(delta**2) component becomes O(0) in
    # SymPy. complete() must not fail with "not sure of order of 0".
    assert tensor_series(0 * Order(delta**2)) == 0
    t2.complete("^,_,_")

    lowered = t2.tensor[0]
    assert lowered[0][0][1] == 0
    assert str(lowered[0][0][0]) != "O(0)"

from .core import Expr, latex, display_IP, Math_IP


def display(a, b=None):
    '''
    a is an element from sympy
    b is a string e.g. "T^{a}_{b}^{c}"
    '''

    if not isinstance(a, Expr):
        raise TypeError("The argument must be a single element, not a list or array.")

    string = str(latex(a))

    if b is not None:
        string = "%s = %s" % (b, string)

    display_IP(Math_IP(string))

from IPython.display import display as display_IP, Math as Math_IP, Latex as Latex_IP
from importlib.metadata import distributions
import re

__required = {'jupyter','numpy' ,'sympy', 'tqdm'}
__installed = {
    re.sub(r"[-_.]+", "-", distribution.metadata["Name"]).lower()
    for distribution in distributions()
}
__missing = __required - __installed

if len(__missing) != 0:
    # This condition is to allow pytearcat to work in environments with jupyter-core and other 
    # jupyter instances that are not exacly recognized as jupyter. (Fixes import bug in Google Colab)
    if 'jupyter' in __missing:
        for pkg in __installed:
            if 'jupyter' in pkg:
                __missing -= {'jupyter'}

    if __missing:
        raise(EnvironmentError("There are missing modules:", __missing))

from sympy import *


def get_name(f):

    return f.name

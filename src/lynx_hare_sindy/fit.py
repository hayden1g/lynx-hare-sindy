import numpy as np
import pysindy as ps

# True coefficients. Columns are the library terms, in PySINDy's order:
#                 1     H     L    H^2   HL    L^2
TRUE_COEFS = np.array([
    [0.0,  1.0,  0.0, 0.0, -0.1,   0.0],   # dH/dt =  1.0 H - 0.1 HL
    [0.0,  0.0, -1.5, 0.0,  0.075, 0.0],   # dL/dt = -1.5 L + 0.075 HL
])


def fit_sindy(t, X, threshold=0.05, diff=None):
    model = ps.SINDy(
        optimizer=ps.STLSQ(threshold=threshold),
        feature_library=ps.PolynomialLibrary(degree=2),
        differentiation_method=diff or ps.FiniteDifference(),
    )
    model.fit(X, t=t, feature_names=["H", "L"])
    return model


def has_correct_terms(model):
    found = model.coefficients() != 0
    true = TRUE_COEFS != 0
    return np.array_equal(found, true)
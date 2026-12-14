import numpy as np
from scipy.integrate import solve_ivp

TRUE_PARAMS = {"alpha": 1.0, "beta": 0.1, "delta": 0.075, "gamma": 1.5}


def lotka_volterra(t, state, alpha, beta, delta, gamma):
    H, L = state
    dH = alpha * H - beta * H * L
    dL = delta * H * L - gamma * L
    return [dH, dL]


def simulate_lv(t_end, n_points, start=(10.0, 5.0), params=TRUE_PARAMS):
    t = np.linspace(0, t_end, n_points)
    sol = solve_ivp(
        lotka_volterra,
        (0, t_end),
        start,
        t_eval=t,
        args=(params["alpha"], params["beta"], params["delta"], params["gamma"]),
        rtol=1e-10,
        atol=1e-10,
    )
    return t, sol.y.T

def add_noise(X, noise_level, seed):
    rng = np.random.default_rng(seed)
    spread = X.std(axis=0)
    return X + noise_level * spread * rng.standard_normal(X.shape)
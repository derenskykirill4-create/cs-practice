import numpy as np


def make_hours():
    return np.arange(0, 24, 3).tolist()

def vector_report(values):
    v = np.asarray(values, dtype=float)
    return { "third": v[2].item(),
             "last": v[-1].item(),
             "middle": v[2:6].tolist(),
             "every_second": v[::2].tolist(),
             "reversed": v[::-1].tolist(),
             }

def change_vector(values):
    v = np.asarray(values, dtype=float).copy()
    v[2:4] = 99
    v[::2] = -1
    return v.tolist()

def cap_above(values, limit):
    v = np.asarray(values, dtype=float).copy()
    mask = v > limit
    v[mask] = limit
    return v.tolist()

def celsius_to_fahrenheit(values):
    v = np.asarray(values, dtype=float)
    return (v * 9 / 5 + 32).tolist()






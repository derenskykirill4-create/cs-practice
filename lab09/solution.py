import numpy as np



def make_hours() -> list[int]:
    z = np.arange(0, 24, 3).tolist()
    return z

def vector_report(values: list[float]) -> dict:
    z = np.array(values, dtype=float)
    n = len(z)
    third = n // 3
    start = (n - third) // 2 # центрируем среднюю треть
    ext = {
        "third": z[2].item(),
        "last": z[-1].item(),
        "middle": z[start:start + third].tolist(),
        "every_second": z[::2].tolist(),
        "reversed": z[::-1].tolist(),

}
    return ext

def change_vector(values: list[float]) -> list[float]:
    z = np.array(values, dtype=float)
    x = z.copy()
    x[2:5] = 99
    x[::2] = np.full_like(x[::2], -1)
    return x.tolist()

def cap_above(values: list[float], limit: float) -> list[float]:
    z = np.array(values, dtype=float)
    z[z > limit] = limit
    return z.tolist()

def celsius_to_fahrenheit(values: list[float]) -> list[float]:
    z = np.array(values, dtype=float)
    y = z * 9 / 5 + 32
    return y.tolist()






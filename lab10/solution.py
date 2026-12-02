import numpy as np

def make_table(rows, columns):
    return np.arange(rows*columns).reshape(rows, columns).tolist()

def rectangle(matrix, row_start, row_stop, column_start, column_stop):
    return np.array(matrix)[row_start:row_stop, column_start:column_stop].tolist()

def replace_rectangle(matrix, row_start, row_stop, column_start, column_stop, value):
    z = np.array(matrix).copy()
    z[row_start:row_stop, column_start:column_stop] = value
    return z.tolist()

def matrix_vector_product(matrix, vector):
    m = np.array(matrix)
    v = np.array(vector)
    return (m @ v).tolist()

def matrix_multiply(left, right):
    l = np.array(left)
    r = np.array(right)
    return (l @ r).tolist()

def transpose_matrix(matrix):
    m = np.array(matrix)
    return m.T.tolist()

def solve_system(matrix, vector):
    m = np.array(matrix)
    v = np.array(vector)
    return np.round(np.linalg.solve(m, v), 6).tolist()

def tensor_channel_mean(tensor):
    t = np.array(tensor)
    return t.mean(axis=-1).tolist()

def point_distance(first, second):
    f = np.array(first)
    sec = np.array(second)
    return float(np.round(np.linalg.norm(f-sec), 6))
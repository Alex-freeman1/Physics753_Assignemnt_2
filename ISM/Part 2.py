# -*- coding: utf-8 -*-
"""
Created on Sun Oct 19 22:06:24 2025

@author: alexa
"""


import numpy as np
import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import curve_fit

font_size = 25

# E_arr = np.array([580, 660, 1000, 1500, 2250, 2580])
# N_arr = np.array([34.4, 34.1, 33.2, 32.4, 31.4, 31.4])

E_arr = np.array([580, 663, 1049, 1524, 2240])
N_arr = np.array([34.44, 34.07, 33.2, 32.39, 31.4])

def lin_func(m, x, c):
    return -m * x + c

init_vec = [1/200, 35]

# Fit
p_fit, p_cov = curve_fit(lin_func, E_arr, N_arr, p0=init_vec)
err = np.sqrt(np.diag(p_cov))
m_err, c_err = err

slope = p_fit[0]
# print(slope**-1)

inter_c = p_fit[1]
print(inter_c)

plt.scatter(E_arr, N_arr)
plt.plot(E_arr, lin_func(E_arr, *p_fit), color="crimson", label="Fit")
plt.title("Rotation Diagram fitted line", fontsize = font_size)
plt.xlabel(r"$E_{u}$", fontsize = font_size)
plt.ylabel(r"$ln(\frac{N_u}{g_u})$", fontsize = font_size)
plt.grid(True)
plt.show()
# -*- coding: utf-8 -*-
"""
Created on Thu Oct 16 22:58:53 2025

@author: alexa
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import curve_fit


font_size = 25


sigma = 5.670374419e-8 
pi = np.pi

file_path = r"C:\Users\alexa\OneDrive - The University of Auckland\Desktop\UNI\Year 4\Physics 753\Assignment 2 - Curan\L-T_data.csv"
df = pd.read_csv(file_path)

luminosity = df["L"]
temperature = df["T"] 

lum_arr = np.array(luminosity)
temp_arr = np.array(temperature)

log_l = np.log10(lum_arr)
log_t = np.log10(temp_arr)

mask = log_t > 3.7
log_t = log_t[mask]
log_l = log_l[mask]


def lin_func(x, m, c):
    return m * x + c


init_vec = [5, 22]

# Fit
p_fit, p_cov = curve_fit(lin_func, log_t, log_l, p0=init_vec)
err = np.sqrt(np.diag(p_cov))
m_err, c_err = err

# Extract fit parameters
m_fit, c_fit = p_fit
print(f"Slope (m): {m_fit:.3f} \pm {m_err}")
print(f"Intercept (c): {c_fit:.3f} \pm {c_err}")

# Plot
plt.figure()
plt.scatter(log_t, log_l, label="Data", color="royalblue")
plt.plot(log_t, lin_func(log_t, *p_fit), color="crimson", label="Fit")
plt.xlabel("log(T)", fontsize = font_size)
plt.ylabel("log(L)", fontsize = font_size)
plt.title("Log-log plot of Luminosity vs. Temperature", fontsize = font_size)
plt.legend()
plt.grid(True)
plt.show()


def lumin(T):
    L = (10**c_fit) * T**m_fit
    return L


Temp_eff = 10000 
Lumin_eff = lumin(Temp_eff)

print(Lumin_eff)

R_eff = np.sqrt(Lumin_eff / (4 * pi * sigma * Temp_eff**4))
print(R_eff * 10**-6) 

#------------------------------------------------------------------------------
h = 6.62607015e-34  
k_B = 1.380649e-23  
c = 299792458.0     

def Q_star(R, v_ion, T):
    A = 8 * (pi * R * v_ion / c)**2
    B = k_B * T / h 
    return A * B * np.e**(-h * v_ion / (k_B * T))


v_ionx = 3.28 * 10**15
Q_calc = Q_star(R_eff, v_ionx, Temp_eff)
print(Q_calc)


alpha_A = 4.19 * 10**-13
n_0 = 10
factor = (Q_calc / (pi * alpha_A * n_0**2))
m_H = 1.673 * 10**-23
Mass = 8 * pi * m_H * n_0 * factor
print(Mass)
    


    
    

import math
import numpy as np
import matplotlib as mpl
import matplotlib.pyplot as plt
z=1+2j
plt.plot(z.real,z.imag,'ro',markersize=12)
#Tune the plot a bit
#Show a text next to the number:
plt.text(z.real,(z.imag+0.1*z.imag),'z')
#Set plot limits
plt.xlim(0,3);plt.ylim(0,3)
#Add axes labels and a grid
x_label='Real';y_label='Imaginary'
plt.xlabel(x_label);plt.ylabel(y_label)
plt.grid()
#Show the plot -unnecessary in a Jupyter notebook
plt.show()
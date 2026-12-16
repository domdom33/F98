import numpy as np
import matplotlib.pyplot as plt
import csv
import pandas as pd
import pdb
import os
# test

df = pd.read_csv ("data/5.2.1 20261201-0001/5.2.1 20261201-0001_1.csv", sep = ";")

print(df['Time'])

time = df['Time'][1:]
voltage = df['Channel B'][1:]


time_start = -20
time_end = 0

breakpoint()
start = np.argwhere(time>time_start ) 
end = np.argwhere(time>time_end ) 
breakpoint()
start = 300
end = 500


plt.plot(time[start:end], voltage[start:end])
plt.show()


###############################################
######This was an old attempt below###########
###############################################
#time = []
#channel_a = []
#channel_b = []
#
## define plotting range 
#start = 300
#end = 500
#
#
#with open ("data/5.2.1 20261201-0001/5.2.1 20261201-0001_1.csv", newline = '') as csvfile:
#    reader = csv.DictReader(csvfile, delimiter = ';')
#    for row in reader:
#        time.append(row['Time'])
#        channel_a.append(row['Channel A'])
#        channel_b.append(row['Channel B'])
#plt.plot(time[start : end],channel_a[start : end])
#plt.show()
###############################################
######This was an old attempt below###########
###############################################

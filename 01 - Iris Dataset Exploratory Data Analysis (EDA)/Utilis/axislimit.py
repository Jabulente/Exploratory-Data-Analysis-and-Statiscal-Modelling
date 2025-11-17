import numpy as np 
import seaborn as sns
import matplotlib.pyplot as plt

def axislimit(ax, data, scale_type='linear', buffer=0.05, axis='x'):
    data_min = np.nanmin(data)
    data_max = np.nanmax(data)
    if data_min == data_max:
        if data_min == 0: data_max = 1
        else:
            data_min *= 0.9
            data_max *= 1.1
    
    range_span = data_max - data_min
    data_min -= buffer * range_span
    data_max += buffer * range_span
    
    if axis == 'x':
        if scale_type == 'log':
            data_min = max(data_min, 1e-3)  # avoid log(0)
            ax.set_xscale('log')
        
        if scale_type == 'percent':
            data_min = max(0, data_min)
            data_max = min(100, data_max)
        
        ax.set_xlim(data_min, data_max)
        
    else:
        if scale_type == 'log':
            data_min = max(data_min, 1e-3)  # avoid log(0)
            ax.set_yscale('log')
        
        if scale_type == 'percent':
            data_min = max(0, data_min)
            data_max = min(100, data_max)
        
        ax.set_ylim(data_min, data_max)
    return ax
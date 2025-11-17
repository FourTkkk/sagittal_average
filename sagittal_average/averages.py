import numpy as np

# def run_averages(file_input='brain_sample.csv', file_output='brain_average.csv'):
#     planes = np.loadtxt(file_input, dtype=int, delimiter=',')
#     averages = planes.mean(axis=0)[np.newaxis, :]
#     np.savetxt(file_output, averages, fmt='%.1f', delimiter=',')

def run_averages(file_input='brain_sample.csv', file_output='brain_average.csv'):
    planes = np.loadtxt(file_input, dtype=int, delimiter=',')

    averages = planes.mean(axis=1)

    np.savetxt(file_output, averages, fmt='%.1f', delimiter=',')


"""Least-squares compensation of simulated Hall sensor thermal drift."""
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from scipy.optimize import curve_fit

from model_simulation import HallSensorThermalModel


class EOLCalibrationOptimizer:
    @staticmethod
    def _trim_polynomial(delta_t, alpha, beta, v_raw):
        return v_raw * (1 + alpha * delta_t + beta * delta_t**2)

    def execute_calibration(self, delta_t, v_raw, v_target):
        def objective_func(dt, a, b):
            return self._trim_polynomial(dt, a, b, v_raw)

        params, _ = curve_fit(objective_func, delta_t, v_target,
                              p0=[0.001, 0.00001],
                              bounds=([-0.01, -0.001], [0.01, 0.001]))
        return tuple(params)


if __name__ == '__main__':
    temperature, delta_t, ideal, raw = HallSensorThermalModel().generate_drift_profile()
    optimizer = EOLCalibrationOptimizer()
    alpha, beta = optimizer.execute_calibration(delta_t, raw, ideal)
    corrected = optimizer._trim_polynomial(delta_t, alpha, beta, raw)

    # In-sample errors on synthetic calibration data; not hardware validation.
    rmse_raw = np.sqrt(np.mean((raw - ideal)**2))
    rmse_corrected = np.sqrt(np.mean((corrected - ideal)**2))
    print(f'Alpha: {alpha:.8f}; Beta: {beta:.8f}')
    print(f'Raw RMSE: {rmse_raw:.4f} V')
    print(f'Compensated RMSE: {rmse_corrected:.4f} V')

    fig, ax = plt.subplots(figsize=(10, 5))
    ax.plot(temperature, ideal, 'g--', label='Ideal reference (5.0 V)')
    ax.plot(temperature, raw, 'r-', label='Uncompensated signal')
    ax.plot(temperature, corrected, 'k.', markersize=4, label='Compensated signal')
    ax.set(title='Simulated Digital Thermal Compensation', xlabel='Junction temperature (°C)', ylabel='Output voltage (V)')
    ax.grid(alpha=0.25)
    ax.legend()
    fig.tight_layout()
    fig.savefig(Path(__file__).with_name('hall_sensor_optimized.png'), dpi=180)
    plt.show()

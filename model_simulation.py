"""Simplified Hall sensor thermal sensitivity drift model (academic MIL study)."""
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np


class HallSensorThermalModel:
    def __init__(self, t_ref: float = 25.0, v_ref: float = 5.0):
        self.t_ref = t_ref
        self.v_ideal = v_ref
        # Illustrative model coefficients, not measured sensor specifications.
        self.tc1 = -0.0025
        self.tc2 = -0.00001

    def generate_drift_profile(self, t_min=20.0, t_max=150.0,
                               samples=100, seed=42):
        temperature = np.linspace(t_min, t_max, samples)
        delta_t = temperature - self.t_ref
        ideal = np.full_like(temperature, self.v_ideal)
        noise = np.random.default_rng(seed).normal(0.0, 0.02, samples)
        measured = ideal * (1 + self.tc1 * delta_t + self.tc2 * delta_t**2) + noise
        return temperature, delta_t, ideal, measured


if __name__ == '__main__':
    temperature, _, ideal, measured = HallSensorThermalModel().generate_drift_profile()
    fig, ax = plt.subplots(figsize=(10, 5))
    ax.plot(temperature, ideal, 'g--', label='Ideal reference (5.0 V)')
    ax.plot(temperature, measured, 'r-', label='Uncompensated signal')
    ax.set(title='Simulated Hall Sensor Thermal Drift', xlabel='Junction temperature (°C)', ylabel='Output voltage (V)')
    ax.grid(alpha=0.25)
    ax.legend()
    fig.tight_layout()
    fig.savefig(Path(__file__).with_name('hall_sensor_simulation.png'), dpi=180)
    plt.show()

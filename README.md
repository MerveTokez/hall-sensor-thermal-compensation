# Hall Sensor Thermal Drift Compensation

### Physics Engineering Academic Project | Ankara University | May 2026

## Project Overview

This project investigates temperature-dependent sensitivity drift in Hall sensors used in 800V SiC-based electric vehicle traction inverters.

The aim is to compensate for thermal signal degradation through mathematical modeling and digital calibration rather than hardware modification.

## Methodology

- Physics-based behavioral sensor modeling
- Temperature-dependent sensitivity drift simulation
- Additive White Gaussian Noise (AWGN)
- Second-order polynomial compensation
- Least-squares parameter estimation
- Model-in-the-Loop (MIL) simulation

The sensor response is modeled over a temperature range of 20–150°C using Python. Compensation coefficients are estimated using SciPy optimization tools.

## Simulation Results

### Before Compensation

![Thermal Drift](hall_sensor_simulation.png)

### After Compensation

![Compensated Signal](hall_sensor_optimized.png)

| Performance Metric | Result |
|---|---:|
| Uncompensated RMSE | 1.2270 V |
| Compensated RMSE | 0.0593 V |
| RMSE Reduction | 95.17% |

## Technologies

- Python
- NumPy
- SciPy
- Matplotlib
- Object-Oriented Programming (OOP)

## Installation and Usage

Install the required dependencies:

```bash
pip install -r requirements.txt
```

Run the thermal drift simulation:

```bash
python model_simulation.py
```

Run the calibration and compensation algorithm:

```bash
python calibration_optimizer.py
```

## Limitations

This project is an academic proof of concept based on a simplified behavioral model and synthetic data. The reported performance represents in-sample simulation results, not experimental hardware validation.

## Author

Merve Tökez

Physics Engineering | Ankara University

[LinkedIn](https://www.linkedin.com/in/merve-t%C3%B6kez-048527246/)

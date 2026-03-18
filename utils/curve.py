import numpy as np
from scipy.interpolate import make_interp_spline

class YieldCurve:
    def __init__(self, maturities, yields):
        self.maturities = np.array(maturities)
        self.yields = np.array(yields)
        self.spline = make_interp_spline(self.maturities, self.yields, k=3)

    def get_curve(self, dense_points=100):
        x_dense = np.linspace(self.maturities[0], self.maturities[-1], dense_points)
        y_dense = self.spline(x_dense)
        return x_dense, y_dense

    @staticmethod
    def find_inversion_points(x, y):
        # Inversion: where the curve decreases (downward slope)
        dy = np.diff(y)
        inversion_indices = np.where(dy < 0)[0]
        return x[inversion_indices + 1], y[inversion_indices + 1]

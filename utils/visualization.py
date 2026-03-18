import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation
from matplotlib import cm
from .curve import YieldCurve

plt.style.use('dark_background')

class YieldCurveAnimator:
    def __init__(self, curves, maturities, interval=80, fade_steps=15):
        self.curves = curves
        self.maturities = maturities
        self.interval = interval
        self.fade_steps = fade_steps
        self.fig, self.ax = plt.subplots(figsize=(10, 6))
        self.lines = []
        self.legends = []
        self.colors = cm.plasma(np.linspace(0.2, 1, fade_steps+1))
        self.trail_alpha = np.linspace(0.15, 1, fade_steps+1)
        self._setup_plot()

    def _setup_plot(self):
        self.ax.set_facecolor('#181a20')
        self.ax.set_xlim(self.maturities[0], self.maturities[-1])
        self.ax.set_ylim(0.01, 0.055)
        self.ax.set_xlabel('Maturity (Years)', fontsize=14, color='w')
        self.ax.set_ylabel('Yield', fontsize=14, color='w')
        self.ax.set_title('Yield Curve Evolution', fontsize=18, color='w', pad=20)
        self.ax.grid(True, color='#333', alpha=0.25)

    def _draw_curve(self, x, y, color, alpha, linewidth=2.5, glow=True, zorder=2):
        # Draw main line
        line, = self.ax.plot(x, y, color=color, alpha=alpha, lw=linewidth, zorder=zorder)
        if glow:
            for lw, a in zip([8, 14, 22], [0.08, 0.04, 0.02]):
                self.ax.plot(x, y, color=color, alpha=a*alpha, lw=lw, zorder=zorder-1)
        return line

    def _highlight_inversions(self, x, y):
        inv_x, inv_y = YieldCurve.find_inversion_points(x, y)
        if len(inv_x) > 0:
            self.ax.scatter(inv_x, inv_y, color='#ff4c6d', s=80, edgecolor='w', lw=1.5, zorder=5, label='Inversion')

    def animate(self):
        def update(frame):
            self.ax.cla()
            self._setup_plot()
            # Draw trailing curves
            for i in range(self.fade_steps, 0, -1):
                idx = frame - i
                if idx >= 0:
                    x, y = self.curves[idx].get_curve()
                    self._draw_curve(x, y, color=self.colors[i-1], alpha=self.trail_alpha[i-1], linewidth=2, glow=True, zorder=1)
            # Draw current curve
            x, y = self.curves[frame].get_curve()
            main_line = self._draw_curve(x, y, color='#00ffe7', alpha=1, linewidth=3.5, glow=True, zorder=3)
            self._highlight_inversions(x, y)
            # Legend
            self.ax.legend(['Current', 'Inversion'], loc='upper left', fontsize=12, facecolor='#222', edgecolor='w')
            # Time annotation
            self.ax.text(0.98, 0.02, f'Time: {frame+1}', color='#fff', fontsize=13, ha='right', va='bottom', transform=self.ax.transAxes, alpha=0.85)
            return [main_line]

        anim = FuncAnimation(self.fig, update, frames=len(self.curves), interval=self.interval, blit=False, repeat=False)
        plt.show()

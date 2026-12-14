# lynx-hare-sindy

Testing how robust sparse model discovery (SINDy) is on the Hudson's Bay Company lynx–hare pelt data.

**Status:** in progress. Phase 1 (simulated warm-up) is done; work on the real data has not started yet.

## Question

The lynx–hare pelt records are a classic test case for discovering equations from data, and SINDy is often reported to recover predator–prey (Lotka–Volterra) dynamics from them. But the most common version of the data has only 21 yearly points, and several different versions of the dataset exist.

This project asks: **does SINDy find the same model when you change the dataset version, the way derivatives are estimated, or the SINDy variant used?**

## Plan

1. **Warm-up on simulated data** *(done, see below)*: fit SINDy to a simulated Lotka–Volterra system with known coefficients, and measure how recovery degrades with noise and fewer data points.
2. **Reproduce a published result** on the 1900–1920 data.
3. **Robustness comparison:** across dataset versions, derivative estimators, and SINDy variants (standard STLSQ and ensemble), record which terms appear and how stable their coefficients are.
4. **Write-up** of what holds up, what doesn't, and the data's limitations (pelt counts are only a proxy for population size).

## Phase 1 findings: simulated data

**Setup.** I simulated a Lotka–Volterra system with known coefficients (dH/dt = 1.0 H − 0.1 HL, dL/dt = −1.5 L + 0.075 HL) over two cycles, matching the span of the 1900–1920 data. I fit SINDy with a degree-2 polynomial library and STLSQ (threshold 0.05), varying the number of points (400, 100, 50, 21) and the noise level (0–10% of each variable's standard deviation). A run counts as a success only if SINDy keeps exactly the true terms, with nothing missing and nothing extra. Each setting was repeated with 20 random noise seeds. Code: `notebooks/01_lv_warmup.ipynb`.

**Results.**

- **21 points failed even without noise.** With only 21 points over two cycles, the measurements are too far apart for finite differences to estimate the derivatives accurately, so the correct terms were never recovered. Giving SINDy the exact derivatives at the same 21 points recovered the true model, which shows the derivative estimates are the cause.
- **Noise breaks it quickly, even with 400 points.** At 400 points, 1% noise dropped the success rate from 100% to 30%.
- **Smoothing helped only with many points.** With derivative smoothing (Savitzky–Golay, PySINDy's default 11-point window), the 400-point success rate at 1% noise rose from 30% to 80%. With 100 points or fewer, success dropped to 0% at every noise level, including 100 points with no noise, which had been 100% without smoothing. This is because with fewer points, the 11-point smoothing window covers a large part of a cycle and flattens the peaks, distorting the true signal. With 400 points, the window is small compared to a cycle.

![Success rate without smoothing](results/lv_success_heatmap.png)

![Success rate with smoothing](results/lv_success_heatmap_smoothed.png)

**What this suggests for the real data:** with 21 yearly points, plain SINDy with estimated derivatives is unlikely to recover Lotka–Volterra dynamics, so the choice of derivative method and SINDy variant may matter more than anything else.

## Data

Sources for each dataset version will be documented in `data/README.md` as they are added.

## Setup

Requires [uv](https://docs.astral.sh/uv/).

```bash
git clone https://github.com/hayden1g/lynx-hare-sindy.git
cd lynx-hare-sindy
uv sync
```

## References

- Brunton, S. L., Proctor, J. L., & Kutz, J. N. (2016). Discovering governing equations from data by sparse identification of nonlinear dynamical systems. *PNAS*, 113(15), 3932–3937.
- PySINDy: https://github.com/dynamicslab/pysindy

## License

MIT
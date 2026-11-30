# lynx-hare-sindy

Testing how robust sparse model discovery (SINDy) is on the Hudson's Bay Company lynx–hare pelt data.

**Status:** in progress. No results yet.

## Question

The lynx–hare pelt records are a classic test case for discovering equations from data, and SINDy is often reported to recover predator–prey (Lotka–Volterra) dynamics from them. But the most common version of the data has only 21 yearly points, and several different versions of the dataset exist.

This project asks: **does SINDy find the same model when you change the dataset version, the way derivatives are estimated, or the SINDy variant used?**

## Plan

1. **Warm-up on simulated data:** fit SINDy to a simulated Lotka–Volterra system with known coefficients, and measure how recovery degrades with noise and fewer data points.
2. **Reproduce a published result** on the 1900–1920 data.
3. **Robustness comparison:** across dataset versions, derivative estimators, and SINDy variants (standard STLSQ and ensemble), record which terms appear and how stable their coefficients are.
4. **Write-up** of what holds up, what doesn't, and the data's limitations (pelt counts are only a proxy for population size).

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
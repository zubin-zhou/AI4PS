# AI4PS · Choosing Models for Planetary Crater Surveys

**When Pixel Overlap Misses the Value of Weight Reuse**

Zhibin Zhou, Yunlong Li, Yanjie Fu and Ziming Zou

Which model puts more known craters on a limited inspection list? This companion package recovers the paper's main point estimates from 960 survey records across the Moon, Mars, Mercury and Ceres. A separate experiment evaluates reasoning language model proposals on four Mars classification tasks.

## Run in under a minute

Use Python 3.9 or newer. The script needs only the standard library and runs offline.

```sh
git clone https://github.com/zubin-zhou/AI4PS.git
cd AI4PS
python reproduce.py
```

### Check your output

Mean catalog recall differences in percentage points at the main candidate limit, with equal weight per body.

| Region | Input | Single-source LoRA minus retraining | Three-source LoRA minus analytic WSE |
|---|---|---:|---:|
| Original | Elevation | +4.80 | +5.68 |
| Original | Grayscale | +9.25 | +5.49 |
| West | Elevation | +4.33 | +5.57 |
| West | Grayscale | +8.02 | +6.50 |

## Follow the three questions

1. **When does reuse pay?** [Surveys](data/surveys.csv) and [preparation costs](data/cost.csv) support Table 2. Each run uses 32 labeled target tiles. S trains from scratch. L averages scores over three possible single donors. W fits an analytic readout after averaging three donors and refreshing normalization. G continues from that average with LoRA. Ready assumes trained donors. First use adds serial donor training. Neither includes human review.
2. **When do rankings change?** Compare pixel IoU with hits divided by eligible centers. [Mercury elevation](data/mercury.csv) groups reference craters after matching a single list per run. W leads overall, G leads in the largest bin. This post hoc split cannot establish a switching threshold.
3. **Can an rLLM improve selection?** [Session differences](data/selection.csv) reconstruct Table 6. The best attainable gain minus the change in calibration loss gives the gain after selection. Refit uses the same six proposals. These sessions concern classification only.

## Data conventions

- H and P denote elevation and grayscale. R and U denote a residual network and U-Net. Lunar and mola identify the Moon and Mars. Each architecture has five training draws. Source is populated for L. Missing IoU entries are unavailable in the released summaries.
- Eligible, cap, listed and hits count reference centers, allowed candidates, submitted candidates and matches. IoU and recall use percent. Both center and diameter errors must be within 25% of reference diameter. Diameter bins start at 0, 64 and 128 nominal pixels.
- Cost fields ready, first, query100 and extract_cpu_s use seconds. Labels and sources count historical masks and models. Remaining counts are survey averages.
- Selection fields mean4, reachable, loss and actual give proposal minus control differences in score points for average candidate, best with fallback, selection loss and calibrated pick.

## Scope

These development regions share fitted models and products. The results measure recovery of catalog entries. New discoveries require geological verification. This release supports point-estimate checks only. It excludes training, raw imagery, annotations, checkpoints, private sessions and resampling inputs for confidence intervals. See the manuscript appendices for data providers and fitting procedures.

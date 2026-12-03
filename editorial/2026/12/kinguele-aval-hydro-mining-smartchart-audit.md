# Kinguélé Aval hydroelectric mining — 100-format compatibility audit

Manifest blob dd4c93701870b98b8cc0ff1008747a15382d178a. All 100 formats screened for compatibility, not a new visual audit of every chart. Primary source: https://en.powerchina.cn/2026-12/01/c_829138.htm (December 1 report of November 22 first-unit grid connection; full text republished December 2 at https://www.marketscreener.com/news/power-construction-of-china-powerchina-built-hydropower-plant-in-gabon-begins-generating-electrici-ce7851dcd88df627). Owner https://asonha.com/en/ expects 205 GWh annually at nominal 35 MW; contractor cites ~200 GWh at 34.95 MW. No mining allocation. Model: hypothetical independent 1 MW facility, 90% ASIC input 900 kW, efficiencies 9, 12, 15 J/TH yield 100, 75, 60 PH/s online. #9 bar selected over #13 lollipop and #22 dot.

| # | Format | Assessment |
|---:|---|---|
| 1 | Line | Possible deterministic inverse-efficiency curve/scatter, but only three chosen scenarios; no observed time series. |
| 2 | Area | No chronological observations, schedule, forecast or market series. |
| 3 | Stacked area | No chronological observations, schedule, forecast or market series. |
| 4 | Step | No chronological observations, schedule, forecast or market series. |
| 5 | Candlestick | No chronological observations, schedule, forecast or market series. |
| 6 | Sparkline | No chronological observations, schedule, forecast or market series. |
| 7 | Slopegraph | No chronological observations, schedule, forecast or market series. |
| 8 | Bump chart | No chronological observations, schedule, forecast or market series. |
| 9 | Bar | Rank 1: compare modeled hashrates at identical 1 MW facility input with three ASIC efficiencies; zero baseline. |
| 10 | Grouped bars | Single measure per scenario; no grouping or pairs. |
| 11 | Stacked bars | Alternatives are not additive parts, stages or flows. |
| 12 | 100% stacked bars | Alternatives are not additive parts, stages or flows. |
| 13 | Lollipop | Rank 2: lollipop comparison. |
| 14 | Dumbbell | Single measure per scenario; no grouping or pairs. |
| 15 | Bullet | No actual-target pair, signed effects or normalized multiple metrics. |
| 16 | Waterfall | Alternatives are not additive parts, stages or flows. |
| 17 | Pareto | Alternatives are not additive parts, stages or flows. |
| 18 | Tornado | No actual-target pair, signed effects or normalized multiple metrics. |
| 19 | Histogram | No measured distribution or ordered samples. |
| 20 | Box plot | No measured distribution or ordered samples. |
| 21 | Violin | No measured distribution or ordered samples. |
| 22 | Dot plot | Rank 3: dot comparison. |
| 23 | Density curve | No measured distribution or ordered samples. |
| 24 | Scatter | Possible deterministic inverse-efficiency curve/scatter, but only three chosen scenarios; no observed time series. |
| 25 | Bubble | No independent multivariate measurements, geometry, optimization or clusters. |
| 26 | Heatmap | No independent multivariate measurements, geometry, optimization or clusters. |
| 27 | Hexbin | No measured distribution or ordered samples. |
| 28 | Donut | Alternatives are not additive parts, stages or flows. |
| 29 | Treemap | Alternatives are not additive parts, stages or flows. |
| 30 | Waffle | Alternatives are not additive parts, stages or flows. |
| 31 | Sunburst | Alternatives are not additive parts, stages or flows. |
| 32 | Sankey | Alternatives are not additive parts, stages or flows. |
| 33 | Funnel | Alternatives are not additive parts, stages or flows. |
| 34 | Gantt | No chronological observations, schedule, forecast or market series. |
| 35 | Calendar heatmap | No chronological observations, schedule, forecast or market series. |
| 36 | Control chart | No uncertainty intervals, process control or failure records. |
| 37 | Gauge | No actual-target pair, signed effects or normalized multiple metrics. |
| 38 | Radar | No actual-target pair, signed effects or normalized multiple metrics. |
| 39 | Choropleth map | No spatial, vector or network data. |
| 40 | Proportional-symbol map | No spatial, vector or network data. |
| 41 | Ridgeline plot | No measured distribution or ordered samples. |
| 42 | Q–Q plot | No measured distribution or ordered samples. |
| 43 | P–P plot | No measured distribution or ordered samples. |
| 44 | ECDF plot | No measured distribution or ordered samples. |
| 45 | Forest plot | No uncertainty intervals, process control or failure records. |
| 46 | Error-bar plot | No uncertainty intervals, process control or failure records. |
| 47 | Residual plot | No independent multivariate measurements, geometry, optimization or clusters. |
| 48 | Autocorrelation plot | No measured distribution or ordered samples. |
| 49 | Partial autocorrelation plot | No measured distribution or ordered samples. |
| 50 | Lag plot | No measured distribution or ordered samples. |
| 51 | Bode plot | No frequency or waveform data. |
| 52 | Nyquist plot | No frequency or waveform data. |
| 53 | Smith chart | No frequency or waveform data. |
| 54 | Nichols chart | No frequency or waveform data. |
| 55 | Root locus plot | No frequency or waveform data. |
| 56 | Spectrogram | No frequency or waveform data. |
| 57 | Power spectral density | No frequency or waveform data. |
| 58 | Quiver plot | No spatial, vector or network data. |
| 59 | Streamline plot | No spatial, vector or network data. |
| 60 | Contour plot | No spatial, vector or network data. |
| 61 | 3D scatter plot | No independent multivariate measurements, geometry, optimization or clusters. |
| 62 | 3D surface plot | No independent multivariate measurements, geometry, optimization or clusters. |
| 63 | 3D mesh plot | No independent multivariate measurements, geometry, optimization or clusters. |
| 64 | Isosurface plot | No independent multivariate measurements, geometry, optimization or clusters. |
| 65 | Ternary plot | Alternatives are not additive parts, stages or flows. |
| 66 | Parallel coordinates | No independent multivariate measurements, geometry, optimization or clusters. |
| 67 | Scatterplot matrix | No independent multivariate measurements, geometry, optimization or clusters. |
| 68 | Carpet plot | No independent multivariate measurements, geometry, optimization or clusters. |
| 69 | Polar plot | No spatial, vector or network data. |
| 70 | Icicle chart | Alternatives are not additive parts, stages or flows. |
| 71 | OHLC bar chart | No chronological observations, schedule, forecast or market series. |
| 72 | Fan chart | No chronological observations, schedule, forecast or market series. |
| 73 | Horizon chart | No chronological observations, schedule, forecast or market series. |
| 74 | Streamgraph | No chronological observations, schedule, forecast or market series. |
| 75 | Drawdown chart | No chronological observations, schedule, forecast or market series. |
| 76 | Order-book depth chart | No order book or population distribution. |
| 77 | Load duration curve | No measured distribution or ordered samples. |
| 78 | Learning curve | No chronological observations, schedule, forecast or market series. |
| 79 | Pareto frontier | No independent multivariate measurements, geometry, optimization or clusters. |
| 80 | Network graph | No spatial, vector or network data. |
| 81 | ROC curve | No classifier or clustering outputs. |
| 82 | Precision-recall curve | No classifier or clustering outputs. |
| 83 | Confusion matrix | No classifier or clustering outputs. |
| 84 | Calibration curve | No classifier or clustering outputs. |
| 85 | SHAP beeswarm plot | No classifier or clustering outputs. |
| 86 | Silhouette plot | No classifier or clustering outputs. |
| 87 | Kaplan–Meier survival curve | No uncertainty intervals, process control or failure records. |
| 88 | Weibull probability plot | No uncertainty intervals, process control or failure records. |
| 89 | Hazard rate curve | No uncertainty intervals, process control or failure records. |
| 90 | Bland–Altman plot | No uncertainty intervals, process control or failure records. |
| 91 | CUSUM chart | No uncertainty intervals, process control or failure records. |
| 92 | EWMA control chart | No uncertainty intervals, process control or failure records. |
| 93 | Eye diagram | No frequency or waveform data. |
| 94 | Constellation diagram | No frequency or waveform data. |
| 95 | Psychrometric chart | No HVAC, flow or refrigerant state measurements. |
| 96 | Moody diagram | No HVAC, flow or refrigerant state measurements. |
| 97 | Pressure–enthalpy diagram | No HVAC, flow or refrigerant state measurements. |
| 98 | Lorenz curve | No order book or population distribution. |
| 99 | Efficient frontier | No independent multivariate measurements, geometry, optimization or clusters. |
| 100 | Dendrogram | No independent multivariate measurements, geometry, optimization or clusters. |

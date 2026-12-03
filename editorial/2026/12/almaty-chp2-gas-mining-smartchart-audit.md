# Almaty CHP-2 natural gas mining — 100-format compatibility audit

Manifest dd4c93701870b98b8cc0ff1008747a15382d178a; 100 formats screened, advanced contracts read. Not a fresh visual audit of every example. Primary sources: https://samruk-energy.kz/en/press-center/news/3021-almaty-chp-2-generates-its-first-power-following-conversion-to-natural-gas-samruk-energy-head-launches-first-gas-turbine (November 28), https://sk.kz/press-center/news/79606/?lang=en (November 30). First unit rated 178.5 MW; initial grid delivery 10 MW, 3,000 rpm and 50 Hz. No mining allocation established. Hypothetical separate 10 MW facility, 90% ASIC allocation, 9 vs 15 J/TH gives 1000 vs 600 PH/s online. At 50%, 75%, 90% full-load utilization, averages 500/300, 750/450, 900/540 PH/s. Facility consumption 43.8, 65.7, 78.84 GWh per 8760 h year assuming zero off-state consumption. Rank 1 #10 grouped bars, rank 2 #14 dumbbell, rank 3 #9 bar.

| # | Format | Assessment |
|---:|---|---|
| 1 | Line | Possible deterministic utilization sensitivity, not observed time or association. |
| 2 | Area | No observed time sequence, schedule, market data or forecast. |
| 3 | Stacked area | No observed time sequence, schedule, market data or forecast. |
| 4 | Step | No observed time sequence, schedule, market data or forecast. |
| 5 | Candlestick | No observed time sequence, schedule, market data or forecast. |
| 6 | Sparkline | No observed time sequence, schedule, market data or forecast. |
| 7 | Slopegraph | No observed time sequence, schedule, market data or forecast. |
| 8 | Bump chart | No observed time sequence, schedule, market data or forecast. |
| 9 | Bar | Rank 3: six single-series bars, less explicit pairing. |
| 10 | Grouped bars | Rank 1: grouped bars compare two ASIC efficiencies at three assumed utilization levels. |
| 11 | Stacked bars | Alternatives not additive components, shares, hierarchy or flows. |
| 12 | 100% stacked bars | Alternatives not additive components, shares, hierarchy or flows. |
| 13 | Lollipop | Possible categorical marks, less explicit grouping. |
| 14 | Dumbbell | Rank 2: dumbbell compares paired results, but magnitude relative to zero less obvious. |
| 15 | Bullet | No actual/target, signed effects or normalized multivariate metrics. |
| 16 | Waterfall | Alternatives not additive components, shares, hierarchy or flows. |
| 17 | Pareto | Alternatives not additive components, shares, hierarchy or flows. |
| 18 | Tornado | No actual/target, signed effects or normalized multivariate metrics. |
| 19 | Histogram | No observed sample distribution or ordered samples. |
| 20 | Box plot | No observed sample distribution or ordered samples. |
| 21 | Violin | No observed sample distribution or ordered samples. |
| 22 | Dot plot | Possible categorical marks, less explicit grouping. |
| 23 | Density curve | No observed sample distribution or ordered samples. |
| 24 | Scatter | Possible deterministic utilization sensitivity, not observed time or association. |
| 25 | Bubble | No independent multivariate observations, geometry, optimization or clusters. |
| 26 | Heatmap | No independent multivariate observations, geometry, optimization or clusters. |
| 27 | Hexbin | No observed sample distribution or ordered samples. |
| 28 | Donut | Alternatives not additive components, shares, hierarchy or flows. |
| 29 | Treemap | Alternatives not additive components, shares, hierarchy or flows. |
| 30 | Waffle | Alternatives not additive components, shares, hierarchy or flows. |
| 31 | Sunburst | Alternatives not additive components, shares, hierarchy or flows. |
| 32 | Sankey | Alternatives not additive components, shares, hierarchy or flows. |
| 33 | Funnel | Alternatives not additive components, shares, hierarchy or flows. |
| 34 | Gantt | No observed time sequence, schedule, market data or forecast. |
| 35 | Calendar heatmap | No observed time sequence, schedule, market data or forecast. |
| 36 | Control chart | No process measurements, intervals, paired methods or failure observations. |
| 37 | Gauge | No actual/target, signed effects or normalized multivariate metrics. |
| 38 | Radar | No actual/target, signed effects or normalized multivariate metrics. |
| 39 | Choropleth map | No spatial, vector or network dataset. |
| 40 | Proportional-symbol map | No spatial, vector or network dataset. |
| 41 | Ridgeline plot | No observed sample distribution or ordered samples. |
| 42 | Q–Q plot | No observed sample distribution or ordered samples. |
| 43 | P–P plot | No observed sample distribution or ordered samples. |
| 44 | ECDF plot | No observed sample distribution or ordered samples. |
| 45 | Forest plot | No process measurements, intervals, paired methods or failure observations. |
| 46 | Error-bar plot | No process measurements, intervals, paired methods or failure observations. |
| 47 | Residual plot | No independent multivariate observations, geometry, optimization or clusters. |
| 48 | Autocorrelation plot | No observed sample distribution or ordered samples. |
| 49 | Partial autocorrelation plot | No observed sample distribution or ordered samples. |
| 50 | Lag plot | No observed sample distribution or ordered samples. |
| 51 | Bode plot | No measured signals or frequency-response data; 50 Hz is a nominal value. |
| 52 | Nyquist plot | No measured signals or frequency-response data; 50 Hz is a nominal value. |
| 53 | Smith chart | No measured signals or frequency-response data; 50 Hz is a nominal value. |
| 54 | Nichols chart | No measured signals or frequency-response data; 50 Hz is a nominal value. |
| 55 | Root locus plot | No measured signals or frequency-response data; 50 Hz is a nominal value. |
| 56 | Spectrogram | No measured signals or frequency-response data; 50 Hz is a nominal value. |
| 57 | Power spectral density | No measured signals or frequency-response data; 50 Hz is a nominal value. |
| 58 | Quiver plot | No spatial, vector or network dataset. |
| 59 | Streamline plot | No spatial, vector or network dataset. |
| 60 | Contour plot | No spatial, vector or network dataset. |
| 61 | 3D scatter plot | No independent multivariate observations, geometry, optimization or clusters. |
| 62 | 3D surface plot | No independent multivariate observations, geometry, optimization or clusters. |
| 63 | 3D mesh plot | No independent multivariate observations, geometry, optimization or clusters. |
| 64 | Isosurface plot | No independent multivariate observations, geometry, optimization or clusters. |
| 65 | Ternary plot | Alternatives not additive components, shares, hierarchy or flows. |
| 66 | Parallel coordinates | No independent multivariate observations, geometry, optimization or clusters. |
| 67 | Scatterplot matrix | No independent multivariate observations, geometry, optimization or clusters. |
| 68 | Carpet plot | No independent multivariate observations, geometry, optimization or clusters. |
| 69 | Polar plot | No spatial, vector or network dataset. |
| 70 | Icicle chart | Alternatives not additive components, shares, hierarchy or flows. |
| 71 | OHLC bar chart | No observed time sequence, schedule, market data or forecast. |
| 72 | Fan chart | No observed time sequence, schedule, market data or forecast. |
| 73 | Horizon chart | No observed time sequence, schedule, market data or forecast. |
| 74 | Streamgraph | No observed time sequence, schedule, market data or forecast. |
| 75 | Drawdown chart | No observed time sequence, schedule, market data or forecast. |
| 76 | Order-book depth chart | No order book or population distribution. |
| 77 | Load duration curve | No observed sample distribution or ordered samples. |
| 78 | Learning curve | No observed time sequence, schedule, market data or forecast. |
| 79 | Pareto frontier | No independent multivariate observations, geometry, optimization or clusters. |
| 80 | Network graph | No spatial, vector or network dataset. |
| 81 | ROC curve | No classifier or clustering outputs. |
| 82 | Precision-recall curve | No classifier or clustering outputs. |
| 83 | Confusion matrix | No classifier or clustering outputs. |
| 84 | Calibration curve | No classifier or clustering outputs. |
| 85 | SHAP beeswarm plot | No classifier or clustering outputs. |
| 86 | Silhouette plot | No classifier or clustering outputs. |
| 87 | Kaplan–Meier survival curve | No process measurements, intervals, paired methods or failure observations. |
| 88 | Weibull probability plot | No process measurements, intervals, paired methods or failure observations. |
| 89 | Hazard rate curve | No process measurements, intervals, paired methods or failure observations. |
| 90 | Bland–Altman plot | No process measurements, intervals, paired methods or failure observations. |
| 91 | CUSUM chart | No process measurements, intervals, paired methods or failure observations. |
| 92 | EWMA control chart | No process measurements, intervals, paired methods or failure observations. |
| 93 | Eye diagram | No measured signals or frequency-response data; 50 Hz is a nominal value. |
| 94 | Constellation diagram | No measured signals or frequency-response data; 50 Hz is a nominal value. |
| 95 | Psychrometric chart | No HVAC, pipe or refrigerant state data. |
| 96 | Moody diagram | No HVAC, pipe or refrigerant state data. |
| 97 | Pressure–enthalpy diagram | No HVAC, pipe or refrigerant state data. |
| 98 | Lorenz curve | No order book or population distribution. |
| 99 | Efficient frontier | No independent multivariate observations, geometry, optimization or clusters. |
| 100 | Dendrogram | No independent multivariate observations, geometry, optimization or clusters. |

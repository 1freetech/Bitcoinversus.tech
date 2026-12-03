# JT-60SA — complete SmartChart compatibility audit

Manifest blob dd4c93701870b98b8cc0ff1008747a15382d178a; all 100 formats screened, advanced data contracts reviewed. Native Python engine not run; no fresh full-resolution visual audit.

Sources: https://fusionforenergy.europa.eu/news/jt60sa-vacuum-pumping-commissioning-upgrades/ (November 23), https://www.iter.org/whatsnew/521 (November 30 digest). JT-60SA is an experimental tokamak, not a commercial electricity source. Hypothetical interruption bridging only: at 90% discharge-path efficiency, stored energy required E=P*t/0.9. At 10,30,60 minutes: 1 MW = 0.185185,0.555556,1.111111 MWh; 5 MW = 0.925926,2.777778,5.555556 MWh. Chart rounds to two decimals. No battery sizing recommendation or verified fusion duty cycle.

| # | Chart | Assessment |
|---:|---|---|
| 1 | Line | Possible deterministic sensitivity curve, but not a measured time series. |
| 2 | Area | No observed time sequence, market data, schedule or forecasts. |
| 3 | Stacked area | No observed time sequence, market data, schedule or forecasts. |
| 4 | Step | No observed time sequence, market data, schedule or forecasts. |
| 5 | Candlestick | No observed time sequence, market data, schedule or forecasts. |
| 6 | Sparkline | No observed time sequence, market data, schedule or forecasts. |
| 7 | Slopegraph | No observed time sequence, market data, schedule or forecasts. |
| 8 | Bump chart | No observed time sequence, market data, schedule or forecasts. |
| 9 | Bar | Rank 2: six standalone bars, less explicit grouping. |
| 10 | Grouped bars | Rank 1: grouped bars compare storage requirements for two load ratings across three hypothetical interruption lengths. |
| 11 | Stacked bars | Alternatives are not additive components, shares, hierarchy or flows. |
| 12 | 100% stacked bars | Alternatives are not additive components, shares, hierarchy or flows. |
| 13 | Lollipop | Possible categorical markers or dumbbells; grouping less clear. |
| 14 | Dumbbell | Possible categorical markers or dumbbells; grouping less clear. |
| 15 | Bullet | No actual/target, threshold, sensitivity decomposition or normalized multiple metrics. |
| 16 | Waterfall | Alternatives are not additive components, shares, hierarchy or flows. |
| 17 | Pareto | Alternatives are not additive components, shares, hierarchy or flows. |
| 18 | Tornado | No actual/target, threshold, sensitivity decomposition or normalized multiple metrics. |
| 19 | Histogram | No measured distribution or ordered samples. |
| 20 | Box plot | No measured distribution or ordered samples. |
| 21 | Violin | No measured distribution or ordered samples. |
| 22 | Dot plot | Possible categorical markers or dumbbells; grouping less clear. |
| 23 | Density curve | No measured distribution or ordered samples. |
| 24 | Scatter | Rank 3: two numeric sensitivity series; scatter is less direct for three selected scenarios. |
| 25 | Bubble | No independent multivariate observations, geometry, optimization or clusters. |
| 26 | Heatmap | No independent multivariate observations, geometry, optimization or clusters. |
| 27 | Hexbin | No measured distribution or ordered samples. |
| 28 | Donut | Alternatives are not additive components, shares, hierarchy or flows. |
| 29 | Treemap | Alternatives are not additive components, shares, hierarchy or flows. |
| 30 | Waffle | Alternatives are not additive components, shares, hierarchy or flows. |
| 31 | Sunburst | Alternatives are not additive components, shares, hierarchy or flows. |
| 32 | Sankey | Alternatives are not additive components, shares, hierarchy or flows. |
| 33 | Funnel | Alternatives are not additive components, shares, hierarchy or flows. |
| 34 | Gantt | No observed time sequence, market data, schedule or forecasts. |
| 35 | Calendar heatmap | No observed time sequence, market data, schedule or forecasts. |
| 36 | Control chart | No process control, confidence intervals or failure samples. |
| 37 | Gauge | No actual/target, threshold, sensitivity decomposition or normalized multiple metrics. |
| 38 | Radar | No actual/target, threshold, sensitivity decomposition or normalized multiple metrics. |
| 39 | Choropleth map | No spatial, vector or network dataset. |
| 40 | Proportional-symbol map | No spatial, vector or network dataset. |
| 41 | Ridgeline plot | No measured distribution or ordered samples. |
| 42 | Q–Q plot | No measured distribution or ordered samples. |
| 43 | P–P plot | No measured distribution or ordered samples. |
| 44 | ECDF plot | No measured distribution or ordered samples. |
| 45 | Forest plot | No process control, confidence intervals or failure samples. |
| 46 | Error-bar plot | No process control, confidence intervals or failure samples. |
| 47 | Residual plot | No independent multivariate observations, geometry, optimization or clusters. |
| 48 | Autocorrelation plot | No measured distribution or ordered samples. |
| 49 | Partial autocorrelation plot | No measured distribution or ordered samples. |
| 50 | Lag plot | No measured distribution or ordered samples. |
| 51 | Bode plot | No signal or frequency measurements. |
| 52 | Nyquist plot | No signal or frequency measurements. |
| 53 | Smith chart | No signal or frequency measurements. |
| 54 | Nichols chart | No signal or frequency measurements. |
| 55 | Root locus plot | No signal or frequency measurements. |
| 56 | Spectrogram | No signal or frequency measurements. |
| 57 | Power spectral density | No signal or frequency measurements. |
| 58 | Quiver plot | No spatial, vector or network dataset. |
| 59 | Streamline plot | No spatial, vector or network dataset. |
| 60 | Contour plot | No spatial, vector or network dataset. |
| 61 | 3D scatter plot | No independent multivariate observations, geometry, optimization or clusters. |
| 62 | 3D surface plot | No independent multivariate observations, geometry, optimization or clusters. |
| 63 | 3D mesh plot | No independent multivariate observations, geometry, optimization or clusters. |
| 64 | Isosurface plot | No independent multivariate observations, geometry, optimization or clusters. |
| 65 | Ternary plot | Alternatives are not additive components, shares, hierarchy or flows. |
| 66 | Parallel coordinates | No independent multivariate observations, geometry, optimization or clusters. |
| 67 | Scatterplot matrix | No independent multivariate observations, geometry, optimization or clusters. |
| 68 | Carpet plot | No independent multivariate observations, geometry, optimization or clusters. |
| 69 | Polar plot | No spatial, vector or network dataset. |
| 70 | Icicle chart | Alternatives are not additive components, shares, hierarchy or flows. |
| 71 | OHLC bar chart | No observed time sequence, market data, schedule or forecasts. |
| 72 | Fan chart | No observed time sequence, market data, schedule or forecasts. |
| 73 | Horizon chart | No observed time sequence, market data, schedule or forecasts. |
| 74 | Streamgraph | No observed time sequence, market data, schedule or forecasts. |
| 75 | Drawdown chart | No observed time sequence, market data, schedule or forecasts. |
| 76 | Order-book depth chart | No order book or population distribution. |
| 77 | Load duration curve | No measured distribution or ordered samples. |
| 78 | Learning curve | No observed time sequence, market data, schedule or forecasts. |
| 79 | Pareto frontier | No independent multivariate observations, geometry, optimization or clusters. |
| 80 | Network graph | No spatial, vector or network dataset. |
| 81 | ROC curve | No model classifier or cluster metrics. |
| 82 | Precision-recall curve | No model classifier or cluster metrics. |
| 83 | Confusion matrix | No model classifier or cluster metrics. |
| 84 | Calibration curve | No model classifier or cluster metrics. |
| 85 | SHAP beeswarm plot | No model classifier or cluster metrics. |
| 86 | Silhouette plot | No model classifier or cluster metrics. |
| 87 | Kaplan–Meier survival curve | No process control, confidence intervals or failure samples. |
| 88 | Weibull probability plot | No process control, confidence intervals or failure samples. |
| 89 | Hazard rate curve | No process control, confidence intervals or failure samples. |
| 90 | Bland–Altman plot | No process control, confidence intervals or failure samples. |
| 91 | CUSUM chart | No process control, confidence intervals or failure samples. |
| 92 | EWMA control chart | No process control, confidence intervals or failure samples. |
| 93 | Eye diagram | No signal or frequency measurements. |
| 94 | Constellation diagram | No signal or frequency measurements. |
| 95 | Psychrometric chart | No psychrometric, pipe or refrigerant state measurements. |
| 96 | Moody diagram | No psychrometric, pipe or refrigerant state measurements. |
| 97 | Pressure–enthalpy diagram | No psychrometric, pipe or refrigerant state measurements. |
| 98 | Lorenz curve | No order book or population distribution. |
| 99 | Efficient frontier | No independent multivariate observations, geometry, optimization or clusters. |
| 100 | Dendrogram | No independent multivariate observations, geometry, optimization or clusters. |

# Sundance solar-storage mining — 100-format SmartChart compatibility audit

Manifest blob dd4c93701870b98b8cc0ff1008747a15382d178a; all 100 formats screened; advanced data contracts reviewed. This is compatibility review, not new full-resolution inspection of all examples.

Primary sources: https://cypresscreekenergy.com/sundance/ and https://core.coop/news-releases/cypress-creeks-sundance-energy-center-reaches-commercial-operation-bringing-local-power-and-lasting-benefits-to-elbert-county/ . 98 MWdc / 75 MWac PV; 50 MW / 200 MWh battery. Ideal nameplate energy / constant load at 5, 10, 20, 50 MW gives 40, 20, 10, 4 h. Assumes fully available 200 MWh delivered at constant load, no other demand, no auxiliary consumption or additional losses. Not measured discharge duration, an actual miner, a supply allocation or guaranteed capacity. CORE contracted all project electricity. Rank 1 #9 bar; rank 2 #13 lollipop; rank 3 #22 dot.

| # | Format | Assessment |
|---:|---|---|
| 1 | Line | Possible deterministic inverse-load sensitivity curve/scatter; four selected load scenarios, no observed time trend or empirical association. |
| 2 | Area | No time series, schedule, forecast or measured market intervals. |
| 3 | Stacked area | No time series, schedule, forecast or measured market intervals. |
| 4 | Step | No time series, schedule, forecast or measured market intervals. |
| 5 | Candlestick | No time series, schedule, forecast or measured market intervals. |
| 6 | Sparkline | No time series, schedule, forecast or measured market intervals. |
| 7 | Slopegraph | No time series, schedule, forecast or measured market intervals. |
| 8 | Bump chart | No time series, schedule, forecast or measured market intervals. |
| 9 | Bar | Rank 1: zero-based categorical bars show nameplate discharge duration at four assumed constant loads. |
| 10 | Grouped bars | Only one measure per scenario; grouping or paired marks unnecessary. |
| 11 | Stacked bars | Scenarios not additive parts, hierarchy, ordered stages or flow. |
| 12 | 100% stacked bars | Scenarios not additive parts, hierarchy, ordered stages or flow. |
| 13 | Lollipop | Rank 2: lollipop shows same durations with less ink. |
| 14 | Dumbbell | Only one measure per scenario; grouping or paired marks unnecessary. |
| 15 | Bullet | No target, sensitivity decomposition, gauge or normalized metrics. |
| 16 | Waterfall | Scenarios not additive parts, hierarchy, ordered stages or flow. |
| 17 | Pareto | Scenarios not additive parts, hierarchy, ordered stages or flow. |
| 18 | Tornado | No target, sensitivity decomposition, gauge or normalized metrics. |
| 19 | Histogram | No sample distribution or ordered observations. |
| 20 | Box plot | No sample distribution or ordered observations. |
| 21 | Violin | No sample distribution or ordered observations. |
| 22 | Dot plot | Rank 3: categorical dot comparison; bars more directly convey magnitude. |
| 23 | Density curve | No sample distribution or ordered observations. |
| 24 | Scatter | Possible deterministic inverse-load sensitivity curve/scatter; four selected load scenarios, no observed time trend or empirical association. |
| 25 | Bubble | No independent multivariate dataset, geometry, optimizer or clusters. |
| 26 | Heatmap | No independent multivariate dataset, geometry, optimizer or clusters. |
| 27 | Hexbin | No sample distribution or ordered observations. |
| 28 | Donut | Scenarios not additive parts, hierarchy, ordered stages or flow. |
| 29 | Treemap | Scenarios not additive parts, hierarchy, ordered stages or flow. |
| 30 | Waffle | Scenarios not additive parts, hierarchy, ordered stages or flow. |
| 31 | Sunburst | Scenarios not additive parts, hierarchy, ordered stages or flow. |
| 32 | Sankey | Scenarios not additive parts, hierarchy, ordered stages or flow. |
| 33 | Funnel | Scenarios not additive parts, hierarchy, ordered stages or flow. |
| 34 | Gantt | No time series, schedule, forecast or measured market intervals. |
| 35 | Calendar heatmap | No time series, schedule, forecast or measured market intervals. |
| 36 | Control chart | No intervals, control limits, paired measurements or failure observations. |
| 37 | Gauge | No target, sensitivity decomposition, gauge or normalized metrics. |
| 38 | Radar | No target, sensitivity decomposition, gauge or normalized metrics. |
| 39 | Choropleth map | No relevant spatial, vector, direction or graph structure. |
| 40 | Proportional-symbol map | No relevant spatial, vector, direction or graph structure. |
| 41 | Ridgeline plot | No sample distribution or ordered observations. |
| 42 | Q–Q plot | No sample distribution or ordered observations. |
| 43 | P–P plot | No sample distribution or ordered observations. |
| 44 | ECDF plot | No sample distribution or ordered observations. |
| 45 | Forest plot | No intervals, control limits, paired measurements or failure observations. |
| 46 | Error-bar plot | No intervals, control limits, paired measurements or failure observations. |
| 47 | Residual plot | No independent multivariate dataset, geometry, optimizer or clusters. |
| 48 | Autocorrelation plot | No sample distribution or ordered observations. |
| 49 | Partial autocorrelation plot | No sample distribution or ordered observations. |
| 50 | Lag plot | No sample distribution or ordered observations. |
| 51 | Bode plot | No frequency response, complex signals or waveform samples. |
| 52 | Nyquist plot | No frequency response, complex signals or waveform samples. |
| 53 | Smith chart | No frequency response, complex signals or waveform samples. |
| 54 | Nichols chart | No frequency response, complex signals or waveform samples. |
| 55 | Root locus plot | No frequency response, complex signals or waveform samples. |
| 56 | Spectrogram | No frequency response, complex signals or waveform samples. |
| 57 | Power spectral density | No frequency response, complex signals or waveform samples. |
| 58 | Quiver plot | No relevant spatial, vector, direction or graph structure. |
| 59 | Streamline plot | No relevant spatial, vector, direction or graph structure. |
| 60 | Contour plot | No relevant spatial, vector, direction or graph structure. |
| 61 | 3D scatter plot | No independent multivariate dataset, geometry, optimizer or clusters. |
| 62 | 3D surface plot | No independent multivariate dataset, geometry, optimizer or clusters. |
| 63 | 3D mesh plot | No independent multivariate dataset, geometry, optimizer or clusters. |
| 64 | Isosurface plot | No independent multivariate dataset, geometry, optimizer or clusters. |
| 65 | Ternary plot | Scenarios not additive parts, hierarchy, ordered stages or flow. |
| 66 | Parallel coordinates | No independent multivariate dataset, geometry, optimizer or clusters. |
| 67 | Scatterplot matrix | No independent multivariate dataset, geometry, optimizer or clusters. |
| 68 | Carpet plot | No independent multivariate dataset, geometry, optimizer or clusters. |
| 69 | Polar plot | No relevant spatial, vector, direction or graph structure. |
| 70 | Icicle chart | Scenarios not additive parts, hierarchy, ordered stages or flow. |
| 71 | OHLC bar chart | No time series, schedule, forecast or measured market intervals. |
| 72 | Fan chart | No time series, schedule, forecast or measured market intervals. |
| 73 | Horizon chart | No time series, schedule, forecast or measured market intervals. |
| 74 | Streamgraph | No time series, schedule, forecast or measured market intervals. |
| 75 | Drawdown chart | No time series, schedule, forecast or measured market intervals. |
| 76 | Order-book depth chart | No order book or population distribution. |
| 77 | Load duration curve | No sample distribution or ordered observations. |
| 78 | Learning curve | No time series, schedule, forecast or measured market intervals. |
| 79 | Pareto frontier | No independent multivariate dataset, geometry, optimizer or clusters. |
| 80 | Network graph | No relevant spatial, vector, direction or graph structure. |
| 81 | ROC curve | No classifier or clustering outputs. |
| 82 | Precision-recall curve | No classifier or clustering outputs. |
| 83 | Confusion matrix | No classifier or clustering outputs. |
| 84 | Calibration curve | No classifier or clustering outputs. |
| 85 | SHAP beeswarm plot | No classifier or clustering outputs. |
| 86 | Silhouette plot | No classifier or clustering outputs. |
| 87 | Kaplan–Meier survival curve | No intervals, control limits, paired measurements or failure observations. |
| 88 | Weibull probability plot | No intervals, control limits, paired measurements or failure observations. |
| 89 | Hazard rate curve | No intervals, control limits, paired measurements or failure observations. |
| 90 | Bland–Altman plot | No intervals, control limits, paired measurements or failure observations. |
| 91 | CUSUM chart | No intervals, control limits, paired measurements or failure observations. |
| 92 | EWMA control chart | No intervals, control limits, paired measurements or failure observations. |
| 93 | Eye diagram | No frequency response, complex signals or waveform samples. |
| 94 | Constellation diagram | No frequency response, complex signals or waveform samples. |
| 95 | Psychrometric chart | No HVAC, hydraulic or refrigerant state measurements. |
| 96 | Moody diagram | No HVAC, hydraulic or refrigerant state measurements. |
| 97 | Pressure–enthalpy diagram | No HVAC, hydraulic or refrigerant state measurements. |
| 98 | Lorenz curve | No order book or population distribution. |
| 99 | Efficient frontier | No independent multivariate dataset, geometry, optimizer or clusters. |
| 100 | Dendrogram | No independent multivariate dataset, geometry, optimizer or clusters. |

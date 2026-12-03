# Enugu coal power — 100-format SmartChart compatibility audit

Manifest blob dd4c93701870b98b8cc0ff1008747a15382d178a. All 100 named formats screened for compatibility; advanced data contract documentation retrieved. Not a fresh visual audit of every example. Primary source: https://eerc.en.gov.ng/news/eerc-welcomes-660mw-enugu-power-plant-groundbreaking (December 2 report of December 1 ceremony; 660 MW first phase of 3,600 MW plan). No operating output or mining allocation established. Model: separate hypothetical 10 MW facility at 50%, 75%, 90% utilization, 8760-hour year and negligible off-state load: 43.8, 65.7, 78.84 GWh. Coal combustion benchmark from EIA https://www.eia.gov/environment/emissions/CO2_vol_mass.php : 95.99 kg CO2/MMBtu average coal; illustrative 10,000 Btu/kWh heat rate yields 0.9599 kg/kWh at generator, not Enugu-specific and excludes delivery losses/upstream emissions. #9 selected over #13 and #22. Duplicate searches: Stanton #38977, Bozhou #39485 rejected; Enugu coal search no published or draft matches.

| # | Format | Assessment |
|---:|---|---|
| 1 | Line | Possible deterministic utilization sensitivity, not a measured time series. |
| 2 | Area | No chronological measurements, schedule, market series or forecast intervals. |
| 3 | Stacked area | No chronological measurements, schedule, market series or forecast intervals. |
| 4 | Step | No chronological measurements, schedule, market series or forecast intervals. |
| 5 | Candlestick | No chronological measurements, schedule, market series or forecast intervals. |
| 6 | Sparkline | No chronological measurements, schedule, market series or forecast intervals. |
| 7 | Slopegraph | No chronological measurements, schedule, market series or forecast intervals. |
| 8 | Bump chart | No chronological measurements, schedule, market series or forecast intervals. |
| 9 | Bar | Rank 1: zero-based categorical bars compare annual modeled energy in GWh. |
| 10 | Grouped bars | One quantity per scenario; no paired series. |
| 11 | Stacked bars | Alternatives are not additive parts, hierarchy or flows. |
| 12 | 100% stacked bars | Alternatives are not additive parts, hierarchy or flows. |
| 13 | Lollipop | Rank 2: lollipop gives same comparison. |
| 14 | Dumbbell | One quantity per scenario; no paired series. |
| 15 | Bullet | No target comparison, signed effects, gauge or normalized multiple metrics. |
| 16 | Waterfall | Alternatives are not additive parts, hierarchy or flows. |
| 17 | Pareto | Alternatives are not additive parts, hierarchy or flows. |
| 18 | Tornado | No target comparison, signed effects, gauge or normalized multiple metrics. |
| 19 | Histogram | No sample distribution or ordered observations. |
| 20 | Box plot | No sample distribution or ordered observations. |
| 21 | Violin | No sample distribution or ordered observations. |
| 22 | Dot plot | Rank 3: dot plot. |
| 23 | Density curve | No sample distribution or ordered observations. |
| 24 | Scatter | Possible deterministic utilization sensitivity, not a measured time series. |
| 25 | Bubble | No independent multivariate data, geometry, optimizer or clusters. |
| 26 | Heatmap | No independent multivariate data, geometry, optimizer or clusters. |
| 27 | Hexbin | No sample distribution or ordered observations. |
| 28 | Donut | Alternatives are not additive parts, hierarchy or flows. |
| 29 | Treemap | Alternatives are not additive parts, hierarchy or flows. |
| 30 | Waffle | Alternatives are not additive parts, hierarchy or flows. |
| 31 | Sunburst | Alternatives are not additive parts, hierarchy or flows. |
| 32 | Sankey | Alternatives are not additive parts, hierarchy or flows. |
| 33 | Funnel | Alternatives are not additive parts, hierarchy or flows. |
| 34 | Gantt | No chronological measurements, schedule, market series or forecast intervals. |
| 35 | Calendar heatmap | No chronological measurements, schedule, market series or forecast intervals. |
| 36 | Control chart | No intervals, process control, paired measurements or failure records. |
| 37 | Gauge | No target comparison, signed effects, gauge or normalized multiple metrics. |
| 38 | Radar | No target comparison, signed effects, gauge or normalized multiple metrics. |
| 39 | Choropleth map | No geographic, vector or network dataset. |
| 40 | Proportional-symbol map | No geographic, vector or network dataset. |
| 41 | Ridgeline plot | No sample distribution or ordered observations. |
| 42 | Q–Q plot | No sample distribution or ordered observations. |
| 43 | P–P plot | No sample distribution or ordered observations. |
| 44 | ECDF plot | No sample distribution or ordered observations. |
| 45 | Forest plot | No intervals, process control, paired measurements or failure records. |
| 46 | Error-bar plot | No intervals, process control, paired measurements or failure records. |
| 47 | Residual plot | No independent multivariate data, geometry, optimizer or clusters. |
| 48 | Autocorrelation plot | No sample distribution or ordered observations. |
| 49 | Partial autocorrelation plot | No sample distribution or ordered observations. |
| 50 | Lag plot | No sample distribution or ordered observations. |
| 51 | Bode plot | No measured frequency response or waveforms. |
| 52 | Nyquist plot | No measured frequency response or waveforms. |
| 53 | Smith chart | No measured frequency response or waveforms. |
| 54 | Nichols chart | No measured frequency response or waveforms. |
| 55 | Root locus plot | No measured frequency response or waveforms. |
| 56 | Spectrogram | No measured frequency response or waveforms. |
| 57 | Power spectral density | No measured frequency response or waveforms. |
| 58 | Quiver plot | No geographic, vector or network dataset. |
| 59 | Streamline plot | No geographic, vector or network dataset. |
| 60 | Contour plot | No geographic, vector or network dataset. |
| 61 | 3D scatter plot | No independent multivariate data, geometry, optimizer or clusters. |
| 62 | 3D surface plot | No independent multivariate data, geometry, optimizer or clusters. |
| 63 | 3D mesh plot | No independent multivariate data, geometry, optimizer or clusters. |
| 64 | Isosurface plot | No independent multivariate data, geometry, optimizer or clusters. |
| 65 | Ternary plot | Alternatives are not additive parts, hierarchy or flows. |
| 66 | Parallel coordinates | No independent multivariate data, geometry, optimizer or clusters. |
| 67 | Scatterplot matrix | No independent multivariate data, geometry, optimizer or clusters. |
| 68 | Carpet plot | No independent multivariate data, geometry, optimizer or clusters. |
| 69 | Polar plot | No geographic, vector or network dataset. |
| 70 | Icicle chart | Alternatives are not additive parts, hierarchy or flows. |
| 71 | OHLC bar chart | No chronological measurements, schedule, market series or forecast intervals. |
| 72 | Fan chart | No chronological measurements, schedule, market series or forecast intervals. |
| 73 | Horizon chart | No chronological measurements, schedule, market series or forecast intervals. |
| 74 | Streamgraph | No chronological measurements, schedule, market series or forecast intervals. |
| 75 | Drawdown chart | No chronological measurements, schedule, market series or forecast intervals. |
| 76 | Order-book depth chart | No order book or population distribution. |
| 77 | Load duration curve | No sample distribution or ordered observations. |
| 78 | Learning curve | No chronological measurements, schedule, market series or forecast intervals. |
| 79 | Pareto frontier | No independent multivariate data, geometry, optimizer or clusters. |
| 80 | Network graph | No geographic, vector or network dataset. |
| 81 | ROC curve | No classifier or cluster outputs. |
| 82 | Precision-recall curve | No classifier or cluster outputs. |
| 83 | Confusion matrix | No classifier or cluster outputs. |
| 84 | Calibration curve | No classifier or cluster outputs. |
| 85 | SHAP beeswarm plot | No classifier or cluster outputs. |
| 86 | Silhouette plot | No classifier or cluster outputs. |
| 87 | Kaplan–Meier survival curve | No intervals, process control, paired measurements or failure records. |
| 88 | Weibull probability plot | No intervals, process control, paired measurements or failure records. |
| 89 | Hazard rate curve | No intervals, process control, paired measurements or failure records. |
| 90 | Bland–Altman plot | No intervals, process control, paired measurements or failure records. |
| 91 | CUSUM chart | No intervals, process control, paired measurements or failure records. |
| 92 | EWMA control chart | No intervals, process control, paired measurements or failure records. |
| 93 | Eye diagram | No measured frequency response or waveforms. |
| 94 | Constellation diagram | No measured frequency response or waveforms. |
| 95 | Psychrometric chart | No HVAC, hydraulic or refrigerant state measurements. |
| 96 | Moody diagram | No HVAC, hydraulic or refrigerant state measurements. |
| 97 | Pressure–enthalpy diagram | No HVAC, hydraulic or refrigerant state measurements. |
| 98 | Lorenz curve | No order book or population distribution. |
| 99 | Efficient frontier | No independent multivariate data, geometry, optimizer or clusters. |
| 100 | Dendrogram | No independent multivariate data, geometry, optimizer or clusters. |

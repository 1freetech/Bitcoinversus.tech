# Dieppe wind mining — chart selection and draft QA

WordPress draft 40025. Current 100-format manifest blob dd4c93701870b98b8cc0ff1008747a15382d178a; screened every listed format for the same two-efficiency, three-utilization scenario structure as the prior Palisades audit. Prior audit applicability checked, not a visual inspection of each example. Selected #10 grouped bars. Model: 10 MW facility, 90% to ASICs, 9 and 15 J/TH; at 35%, 45%, 55% assumed utilization, time-averaged hashrates 350/210, 450/270, 550/330 PH/s. Facility utilization is independent of wind capacity factor. Data are hypothetical. Zero baseline. External chart renderer, not native SmartChart.

Primary source: https://www.oceanwinds.com/news/uncategorized/ocean-winds-completes-turbine-installation-at-dieppe-le-treport-offshore-wind-farm/ . Contractor corroboration: https://www.jandenul.com/news/final-turbine-installed-dieppe-le-treport-offshore-wind-farm . November 27 announcement, 62 turbines installed, 500 MW rated, first power July, commissioning continues. No mining partnership established.

Verified WordPress link readbacks: 39007: publish, https://bitcoinversus.tech/2026/12/01/bitcoin-mining-energy-source-4-wind-texas-kati-83mw/; 39982: publish, https://bitcoinversus.tech/2026/12/02/acme-rajasthan-kelan-50-01mw-solar-flexible-bitcoin-mining-december-2026/; 36015: publish, https://bitcoinversus.tech/2026/11/27/greenvolt-alamogordo-100mw-solar-200mwh-battery-new-mexico-2026/; 39923: publish, https://bitcoinversus.tech/2026/12/02/palisades-800mw-nuclear-restart-bitcoin-mining-uptime-december-2026/.

| # | Format | Assessment |
|---:|---|---|
| 1 | Line | Possible sensitivity curves, but line can imply time trend; avoid for sparse scenarios. |
| 2 | Area | No temporal observations, schedules, market series, forecast bands or cumulative output. |
| 3 | Stacked area | No temporal observations, schedules, market series, forecast bands or cumulative output. |
| 4 | Step | No temporal observations, schedules, market series, forecast bands or cumulative output. |
| 5 | Candlestick | No temporal observations, schedules, market series, forecast bands or cumulative output. |
| 6 | Sparkline | No temporal observations, schedules, market series, forecast bands or cumulative output. |
| 7 | Slopegraph | No temporal observations, schedules, market series, forecast bands or cumulative output. |
| 8 | Bump chart | No temporal observations, schedules, market series, forecast bands or cumulative output. |
| 9 | Bar | Rank 2: six categorical bars with explicit labels; less direct grouping. |
| 10 | Grouped bars | Rank 1: grouped bars compare two efficiencies across three explicitly hypothetical utilization assumptions; equal units, zero baseline. |
| 11 | Stacked bars | Alternatives are not additive components, shares, hierarchy, stages or flows. |
| 12 | 100% stacked bars | Alternatives are not additive components, shares, hierarchy, stages or flows. |
| 13 | Lollipop | Possible categorical lollipops/dots or paired dumbbell; less explicit grouping. |
| 14 | Dumbbell | Possible categorical lollipops/dots or paired dumbbell; less explicit grouping. |
| 15 | Bullet | No actual/target, decomposed sensitivity, threshold or normalized multiple metrics. |
| 16 | Waterfall | Alternatives are not additive components, shares, hierarchy, stages or flows. |
| 17 | Pareto | Alternatives are not additive components, shares, hierarchy, stages or flows. |
| 18 | Tornado | No actual/target, decomposed sensitivity, threshold or normalized multiple metrics. |
| 19 | Histogram | No measured sample distribution or ordered time series. |
| 20 | Box plot | No measured sample distribution or ordered time series. |
| 21 | Violin | No measured sample distribution or ordered time series. |
| 22 | Dot plot | Possible categorical lollipops/dots or paired dumbbell; less explicit grouping. |
| 23 | Density curve | No measured sample distribution or ordered time series. |
| 24 | Scatter | Rank 3: scatter with two series and utilization as numeric independent variable; useful sensitivity view but fewer distinct visual groups. |
| 25 | Bubble | Insufficient independent multivariate observations, geometry, residuals, optimization or clustering. |
| 26 | Heatmap | Insufficient independent multivariate observations, geometry, residuals, optimization or clustering. |
| 27 | Hexbin | No measured sample distribution or ordered time series. |
| 28 | Donut | Alternatives are not additive components, shares, hierarchy, stages or flows. |
| 29 | Treemap | Alternatives are not additive components, shares, hierarchy, stages or flows. |
| 30 | Waffle | Alternatives are not additive components, shares, hierarchy, stages or flows. |
| 31 | Sunburst | Alternatives are not additive components, shares, hierarchy, stages or flows. |
| 32 | Sankey | Alternatives are not additive components, shares, hierarchy, stages or flows. |
| 33 | Funnel | Alternatives are not additive components, shares, hierarchy, stages or flows. |
| 34 | Gantt | No temporal observations, schedules, market series, forecast bands or cumulative output. |
| 35 | Calendar heatmap | No temporal observations, schedules, market series, forecast bands or cumulative output. |
| 36 | Control chart | No process control, intervals, paired methods or failure samples. |
| 37 | Gauge | No actual/target, decomposed sensitivity, threshold or normalized multiple metrics. |
| 38 | Radar | No actual/target, decomposed sensitivity, threshold or normalized multiple metrics. |
| 39 | Choropleth map | No spatial, vector, directional or network dataset. |
| 40 | Proportional-symbol map | No spatial, vector, directional or network dataset. |
| 41 | Ridgeline plot | No measured sample distribution or ordered time series. |
| 42 | Q–Q plot | No measured sample distribution or ordered time series. |
| 43 | P–P plot | No measured sample distribution or ordered time series. |
| 44 | ECDF plot | No measured sample distribution or ordered time series. |
| 45 | Forest plot | No process control, intervals, paired methods or failure samples. |
| 46 | Error-bar plot | No process control, intervals, paired methods or failure samples. |
| 47 | Residual plot | Insufficient independent multivariate observations, geometry, residuals, optimization or clustering. |
| 48 | Autocorrelation plot | No measured sample distribution or ordered time series. |
| 49 | Partial autocorrelation plot | No measured sample distribution or ordered time series. |
| 50 | Lag plot | No measured sample distribution or ordered time series. |
| 51 | Bode plot | No frequency or complex signal measurements. |
| 52 | Nyquist plot | No frequency or complex signal measurements. |
| 53 | Smith chart | No frequency or complex signal measurements. |
| 54 | Nichols chart | No frequency or complex signal measurements. |
| 55 | Root locus plot | No frequency or complex signal measurements. |
| 56 | Spectrogram | No frequency or complex signal measurements. |
| 57 | Power spectral density | No frequency or complex signal measurements. |
| 58 | Quiver plot | No spatial, vector, directional or network dataset. |
| 59 | Streamline plot | No spatial, vector, directional or network dataset. |
| 60 | Contour plot | No spatial, vector, directional or network dataset. |
| 61 | 3D scatter plot | Insufficient independent multivariate observations, geometry, residuals, optimization or clustering. |
| 62 | 3D surface plot | Insufficient independent multivariate observations, geometry, residuals, optimization or clustering. |
| 63 | 3D mesh plot | Insufficient independent multivariate observations, geometry, residuals, optimization or clustering. |
| 64 | Isosurface plot | Insufficient independent multivariate observations, geometry, residuals, optimization or clustering. |
| 65 | Ternary plot | Alternatives are not additive components, shares, hierarchy, stages or flows. |
| 66 | Parallel coordinates | Insufficient independent multivariate observations, geometry, residuals, optimization or clustering. |
| 67 | Scatterplot matrix | Insufficient independent multivariate observations, geometry, residuals, optimization or clustering. |
| 68 | Carpet plot | Insufficient independent multivariate observations, geometry, residuals, optimization or clustering. |
| 69 | Polar plot | No spatial, vector, directional or network dataset. |
| 70 | Icicle chart | Alternatives are not additive components, shares, hierarchy, stages or flows. |
| 71 | OHLC bar chart | No temporal observations, schedules, market series, forecast bands or cumulative output. |
| 72 | Fan chart | No temporal observations, schedules, market series, forecast bands or cumulative output. |
| 73 | Horizon chart | No temporal observations, schedules, market series, forecast bands or cumulative output. |
| 74 | Streamgraph | No temporal observations, schedules, market series, forecast bands or cumulative output. |
| 75 | Drawdown chart | No temporal observations, schedules, market series, forecast bands or cumulative output. |
| 76 | Order-book depth chart | No order book or distribution. |
| 77 | Load duration curve | No measured sample distribution or ordered time series. |
| 78 | Learning curve | No temporal observations, schedules, market series, forecast bands or cumulative output. |
| 79 | Pareto frontier | Insufficient independent multivariate observations, geometry, residuals, optimization or clustering. |
| 80 | Network graph | No spatial, vector, directional or network dataset. |
| 81 | ROC curve | No model classification or clustering metrics. |
| 82 | Precision-recall curve | No model classification or clustering metrics. |
| 83 | Confusion matrix | No model classification or clustering metrics. |
| 84 | Calibration curve | No model classification or clustering metrics. |
| 85 | SHAP beeswarm plot | No model classification or clustering metrics. |
| 86 | Silhouette plot | No model classification or clustering metrics. |
| 87 | Kaplan–Meier survival curve | No process control, intervals, paired methods or failure samples. |
| 88 | Weibull probability plot | No process control, intervals, paired methods or failure samples. |
| 89 | Hazard rate curve | No process control, intervals, paired methods or failure samples. |
| 90 | Bland–Altman plot | No process control, intervals, paired methods or failure samples. |
| 91 | CUSUM chart | No process control, intervals, paired methods or failure samples. |
| 92 | EWMA control chart | No process control, intervals, paired methods or failure samples. |
| 93 | Eye diagram | No frequency or complex signal measurements. |
| 94 | Constellation diagram | No frequency or complex signal measurements. |
| 95 | Psychrometric chart | No HVAC, fluid or refrigerant state data. |
| 96 | Moody diagram | No HVAC, fluid or refrigerant state data. |
| 97 | Pressure–enthalpy diagram | No HVAC, fluid or refrigerant state data. |
| 98 | Lorenz curve | No order book or distribution. |
| 99 | Efficient frontier | Insufficient independent multivariate observations, geometry, residuals, optimization or clustering. |
| 100 | Dendrogram | Insufficient independent multivariate observations, geometry, residuals, optimization or clustering. |

Draft QA: chart #40028; generated 1200×630 conceptual cover #40031; one contextual Siemens Gamesa video mDvS7tizetg, not event footage; four internal links and footer ref 33935 saved. Approved watermark retrieval failed DNS; hosted chart and cover pixels, video playback, desktop/mobile layout, complete social discovery, original social embed not verified. LinkedIn repost surfaced but authentic screenshot not available; omitted. Canonical v13.0 file unavailable; supplied prompt and accessible canonical standards apply. Hold publication and cursor pending QA or explicit exception.

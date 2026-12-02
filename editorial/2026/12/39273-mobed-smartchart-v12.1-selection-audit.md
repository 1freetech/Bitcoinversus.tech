# SmartChart selection audit — WordPress draft 39273

Date: 2026-12-01. Engineer v12.1. Primary #13.

Canonical executable blob: b822e75c31bb5184266b78cc60b6e980a35ec291. [Manifest](https://github.com/1freetech/SmartChart/blob/main/atlas/data-rendered/manifest.json) blob dd4c93701870b98b8cc0ff1008747a15382d178a. All 100 manifest entries screened against the article's same-unit, two-model manufacturer-rated maximum payload dataset. Reviewed base catalog, extension metadata, advanced and 81–100 data contracts. Native Python recommendation engine not run; individual SVG examples not visually inspected. Thus complete format compatibility screening, but not full visual/engine QA.

Source: https://robotics.hyundai.com/unveiled-robots/mobile/mobedNew.do and https://robotics.hyundai.com/assets/file/MobED_manual_EN.pdf (brochure page 5; screenshot inspected). Basic 57 kg, Pro 47 kg. Difference 10 kg, 17.5439% lower relative to Basic. Ratings, not pilot measurements. Chart #09 rendered by external chart service and uploaded as media 39280; native engine not used. Cover resized media 39282, 1200x630. Chart media metadata 2400x1260. Actual image pixels, exact approved watermark, publication, social embed identity and playback not verified. PDF upload not established.

| # | Type | Assessment |
|---:|---|---|
| 1 | Line | Reject: no time series, matched temporal stages, schedule, cumulative output or market interval data. |
| 2 | Area | Reject: no time series, matched temporal stages, schedule, cumulative output or market interval data. |
| 3 | Stacked area | Reject: no time series, matched temporal stages, schedule, cumulative output or market interval data. |
| 4 | Step | Reject: no time series, matched temporal stages, schedule, cumulative output or market interval data. |
| 5 | Candlestick | Reject: no time series, matched temporal stages, schedule, cumulative output or market interval data. |
| 6 | Sparkline | Reject: no time series, matched temporal stages, schedule, cumulative output or market interval data. |
| 7 | Slopegraph | Reject: no time series, matched temporal stages, schedule, cumulative output or market interval data. |
| 8 | Bump chart | Reject: no time series, matched temporal stages, schedule, cumulative output or market interval data. |
| 9 | Bar | Selected: independent same-unit category magnitudes, zero baseline; clearest exact comparison. |
| 10 | Grouped bars | Compatible but unnecessary grouped structure; one metric per model. |
| 11 | Stacked bars | Reject: separate models are not additive components, stages, hierarchy or shares of a common total. |
| 12 | 100% stacked bars | Reject: separate models are not additive components, stages, hierarchy or shares of a common total. |
| 13 | Lollipop | Rank 2: lollipop conveys two amounts on common baseline, but less visually direct than bars. |
| 14 | Dumbbell | Reject: no paired within-model baseline, target, sensitivity scenarios, gauge threshold or normalized multimetric axes. |
| 15 | Bullet | Reject: no paired within-model baseline, target, sensitivity scenarios, gauge threshold or normalized multimetric axes. |
| 16 | Waterfall | Reject: separate models are not additive components, stages, hierarchy or shares of a common total. |
| 17 | Pareto | Reject: separate models are not additive components, stages, hierarchy or shares of a common total. |
| 18 | Tornado | Reject: no paired within-model baseline, target, sensitivity scenarios, gauge threshold or normalized multimetric axes. |
| 19 | Histogram | Reject: two rated values are not a distribution or repeated ordered sample. |
| 20 | Box plot | Reject: two rated values are not a distribution or repeated ordered sample. |
| 21 | Violin | Reject: two rated values are not a distribution or repeated ordered sample. |
| 22 | Dot plot | Rank 3: dot plot can compare two labeled quantities, less explicit magnitude encoding. |
| 23 | Density curve | Reject: two rated values are not a distribution or repeated ordered sample. |
| 24 | Scatter | Reject: no sufficient paired/multivariate observations, geometry, optimization objective set or clustering input. |
| 25 | Bubble | Reject: no sufficient paired/multivariate observations, geometry, optimization objective set or clustering input. |
| 26 | Heatmap | Reject: no sufficient paired/multivariate observations, geometry, optimization objective set or clustering input. |
| 27 | Hexbin | Reject: two rated values are not a distribution or repeated ordered sample. |
| 28 | Donut | Reject: separate models are not additive components, stages, hierarchy or shares of a common total. |
| 29 | Treemap | Reject: separate models are not additive components, stages, hierarchy or shares of a common total. |
| 30 | Waffle | Reject: separate models are not additive components, stages, hierarchy or shares of a common total. |
| 31 | Sunburst | Reject: separate models are not additive components, stages, hierarchy or shares of a common total. |
| 32 | Sankey | Reject: separate models are not additive components, stages, hierarchy or shares of a common total. |
| 33 | Funnel | Reject: separate models are not additive components, stages, hierarchy or shares of a common total. |
| 34 | Gantt | Reject: no time series, matched temporal stages, schedule, cumulative output or market interval data. |
| 35 | Calendar heatmap | Reject: no time series, matched temporal stages, schedule, cumulative output or market interval data. |
| 36 | Control chart | Reject: no operational observations, interval estimates, failure histories, paired instrument readings or control limits. |
| 37 | Gauge | Reject: no paired within-model baseline, target, sensitivity scenarios, gauge threshold or normalized multimetric axes. |
| 38 | Radar | Reject: no paired within-model baseline, target, sensitivity scenarios, gauge threshold or normalized multimetric axes. |
| 39 | Choropleth map | Reject: no relevant geographic, vector, spatial-field, directional or network-edge dataset. |
| 40 | Proportional-symbol map | Reject: no relevant geographic, vector, spatial-field, directional or network-edge dataset. |
| 41 | Ridgeline plot | Reject: two rated values are not a distribution or repeated ordered sample. |
| 42 | Q–Q plot | Reject: two rated values are not a distribution or repeated ordered sample. |
| 43 | P–P plot | Reject: two rated values are not a distribution or repeated ordered sample. |
| 44 | ECDF plot | Reject: two rated values are not a distribution or repeated ordered sample. |
| 45 | Forest plot | Reject: no operational observations, interval estimates, failure histories, paired instrument readings or control limits. |
| 46 | Error-bar plot | Reject: no operational observations, interval estimates, failure histories, paired instrument readings or control limits. |
| 47 | Residual plot | Reject: no sufficient paired/multivariate observations, geometry, optimization objective set or clustering input. |
| 48 | Autocorrelation plot | Reject: two rated values are not a distribution or repeated ordered sample. |
| 49 | Partial autocorrelation plot | Reject: two rated values are not a distribution or repeated ordered sample. |
| 50 | Lag plot | Reject: two rated values are not a distribution or repeated ordered sample. |
| 51 | Bode plot | Reject: no control response, frequency, complex impedance, spectral or communications waveform data. |
| 52 | Nyquist plot | Reject: no control response, frequency, complex impedance, spectral or communications waveform data. |
| 53 | Smith chart | Reject: no control response, frequency, complex impedance, spectral or communications waveform data. |
| 54 | Nichols chart | Reject: no control response, frequency, complex impedance, spectral or communications waveform data. |
| 55 | Root locus plot | Reject: no control response, frequency, complex impedance, spectral or communications waveform data. |
| 56 | Spectrogram | Reject: no control response, frequency, complex impedance, spectral or communications waveform data. |
| 57 | Power spectral density | Reject: no control response, frequency, complex impedance, spectral or communications waveform data. |
| 58 | Quiver plot | Reject: no relevant geographic, vector, spatial-field, directional or network-edge dataset. |
| 59 | Streamline plot | Reject: no relevant geographic, vector, spatial-field, directional or network-edge dataset. |
| 60 | Contour plot | Reject: no relevant geographic, vector, spatial-field, directional or network-edge dataset. |
| 61 | 3D scatter plot | Reject: no sufficient paired/multivariate observations, geometry, optimization objective set or clustering input. |
| 62 | 3D surface plot | Reject: no sufficient paired/multivariate observations, geometry, optimization objective set or clustering input. |
| 63 | 3D mesh plot | Reject: no sufficient paired/multivariate observations, geometry, optimization objective set or clustering input. |
| 64 | Isosurface plot | Reject: no sufficient paired/multivariate observations, geometry, optimization objective set or clustering input. |
| 65 | Ternary plot | Reject: separate models are not additive components, stages, hierarchy or shares of a common total. |
| 66 | Parallel coordinates | Reject: no sufficient paired/multivariate observations, geometry, optimization objective set or clustering input. |
| 67 | Scatterplot matrix | Reject: no sufficient paired/multivariate observations, geometry, optimization objective set or clustering input. |
| 68 | Carpet plot | Reject: no sufficient paired/multivariate observations, geometry, optimization objective set or clustering input. |
| 69 | Polar plot | Reject: no relevant geographic, vector, spatial-field, directional or network-edge dataset. |
| 70 | Icicle chart | Reject: separate models are not additive components, stages, hierarchy or shares of a common total. |
| 71 | OHLC bar chart | Reject: no time series, matched temporal stages, schedule, cumulative output or market interval data. |
| 72 | Fan chart | Reject: no time series, matched temporal stages, schedule, cumulative output or market interval data. |
| 73 | Horizon chart | Reject: no time series, matched temporal stages, schedule, cumulative output or market interval data. |
| 74 | Streamgraph | Reject: no time series, matched temporal stages, schedule, cumulative output or market interval data. |
| 75 | Drawdown chart | Reject: no time series, matched temporal stages, schedule, cumulative output or market interval data. |
| 76 | Order-book depth chart | Reject: no bid/ask book or population distribution. |
| 77 | Load duration curve | Reject: two rated values are not a distribution or repeated ordered sample. |
| 78 | Learning curve | Reject: no time series, matched temporal stages, schedule, cumulative output or market interval data. |
| 79 | Pareto frontier | Reject: no sufficient paired/multivariate observations, geometry, optimization objective set or clustering input. |
| 80 | Network graph | Reject: no relevant geographic, vector, spatial-field, directional or network-edge dataset. |
| 81 | ROC curve | Reject: no labeled classifier results, predicted scores, explainability values or cluster coefficients. |
| 82 | Precision-recall curve | Reject: no labeled classifier results, predicted scores, explainability values or cluster coefficients. |
| 83 | Confusion matrix | Reject: no labeled classifier results, predicted scores, explainability values or cluster coefficients. |
| 84 | Calibration curve | Reject: no labeled classifier results, predicted scores, explainability values or cluster coefficients. |
| 85 | SHAP beeswarm plot | Reject: no labeled classifier results, predicted scores, explainability values or cluster coefficients. |
| 86 | Silhouette plot | Reject: no labeled classifier results, predicted scores, explainability values or cluster coefficients. |
| 87 | Kaplan–Meier survival curve | Reject: no operational observations, interval estimates, failure histories, paired instrument readings or control limits. |
| 88 | Weibull probability plot | Reject: no operational observations, interval estimates, failure histories, paired instrument readings or control limits. |
| 89 | Hazard rate curve | Reject: no operational observations, interval estimates, failure histories, paired instrument readings or control limits. |
| 90 | Bland–Altman plot | Reject: no operational observations, interval estimates, failure histories, paired instrument readings or control limits. |
| 91 | CUSUM chart | Reject: no operational observations, interval estimates, failure histories, paired instrument readings or control limits. |
| 92 | EWMA control chart | Reject: no operational observations, interval estimates, failure histories, paired instrument readings or control limits. |
| 93 | Eye diagram | Reject: no control response, frequency, complex impedance, spectral or communications waveform data. |
| 94 | Constellation diagram | Reject: no control response, frequency, complex impedance, spectral or communications waveform data. |
| 95 | Psychrometric chart | Reject: no humidity/pressure, pipe-flow or thermodynamic state inputs. |
| 96 | Moody diagram | Reject: no humidity/pressure, pipe-flow or thermodynamic state inputs. |
| 97 | Pressure–enthalpy diagram | Reject: no humidity/pressure, pipe-flow or thermodynamic state inputs. |
| 98 | Lorenz curve | Reject: no bid/ask book or population distribution. |
| 99 | Efficient frontier | Reject: no sufficient paired/multivariate observations, geometry, optimization objective set or clustering input. |
| 100 | Dendrogram | Reject: no sufficient paired/multivariate observations, geometry, optimization objective set or clustering input. |

Draft only; do not advance rotation until publication verified with authorized QA clearance.

## Follow-up visual format review — 2026-12-01

At the editor’s request, inspected geometric thumbnails for every format #01–#100: #01–#80 from the 80 actual embedded reference SVGs in `desktop/smartchart.py` (blob `b822e75c31bb5184266b78cc60b6e980a35ec291`); #81–#100 from the twenty archived data-rendered SVGs listed in manifest blob `dd4c93701870b98b8cc0ff1008747a15382d178a`. All 100 previews were rasterized for geometric inspection using a limited custom thumbnail renderer. Original SVG text, exact colors, opacity, and browser rendering were not reproduced; #01–#80 were embedded illustrative references rather than their separate data-rendered examples. This establishes full format-level visual review, not full-resolution asset QA or native Python execution. All twenty #81–#100 source SVGs were retrieved without detected NaN/Infinity/undefined strings. No actual renderer defect is inferred from limitations of the thumbnail renderer. The two-category, same-unit rated payload comparison still favors #09 Bar, then #13 Lollipop and #22 Dot plot. No post change was necessary. WordPress #39273 was already published with authorized QA limitations; its archive matched saved content exactly on readback, and the primary ledger already pointed to #14 Energy & Power. Independent public web retrieval in this follow-up was unavailable; prior ledger records HTTP 200. No duplicate publication or cursor advancement performed.

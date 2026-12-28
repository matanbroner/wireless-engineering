## First five minutes

1. **Name the regression.** Choose one numerator, denominator and time interval. Distinguish first-shot BLER, final discard rate, goodput, airtime efficiency and deadline misses.
2. **Align time.** Join observations by carrier, cell, direction, UE, slot, symbol range and numerology. Carry the measurement epoch, grant application time, decoder outcome and report delivery time separately.
3. **Trace the power.** Record commanded, limited and measured total power. Label the reference plane, calibration, bandwidth, AGC state, antenna combination and noise estimator. Compare like resources.
4. **Trace the block.** Keep PRBs, layer count, waveform, MCS table and index, TBS, HARQ process, NDI, RV and CRC. Separate new payload from retries and padding.
5. **Choose a falsifier.** Repeat one controlled intervention and record which competing hypothesis it rules out. Retain both successes and failures to avoid selection bias.

| Symptom | Compare next | Chapter |
|:---|:---|:---:|
| +3 dB idle power | Density, window, AGC | [37](day-37.html) |
| Power plateau | Request, maximum, actual power | [29](day-29.html) |
| Negative headroom | Reference grant, age, new width | [30](day-30.html) |
| Mirrored spectrum | Known signed tone and I/Q order | [9](day-09.html) |
| Bad edge subcarriers | Pilot residual, filter, notch | [25](day-25.html) |
| BLER bursts | Neighbor overlap and timing residual | [6](day-06.html) |
| High-power failures | Attenuate after PA, then reduce drive | [38](day-38.html) |
| Clean link, idle slots | Process availability and feedback delay | [32](day-32.html) |
| Uplink slows near overhead | Beam age and Doppler rate | [34](day-34.html) |
| Efficiency falls after wider grants | Unique bytes per RB-symbol | [39](day-39.html) |

## Formula sheet

Use linear units inside sums and logarithms. The numerical bandwidth in noise expressions is in hertz. A gain in dB can be added to a level in dBm.

| Quantity | Calculation |
|:---|:---|
| Power ratio | $G=10^{g_{\mathrm{dB}}/10}$ |
| Amplitude ratio at equal impedance | $A=10^{g_{\mathrm{dB}}/20}$ |
| Milliwatts from dBm | $10^{P_{\mathrm{dBm}}/10}$ |
| Equal power, M simultaneous RBs | $P_{\mathrm{RB}}=P_{\mathrm{total}}-10\log_{10}M$ in dBm |
| EIRP | Conducted dBm − feed loss dB + directional gain dBi |
| Free-space loss | $20\log_{10}(4\pi d/\lambda)$ dB with equal length units |
| Thermal power | $kTB$ watts, $k=1.380649\times10^{-23}$ J/K |
| Receiver floor at 290 K | $-174+10\log_{10}B+\mathrm{NF}$ dBm, approximately |
| Linear SINR | $S/(N+\sum I_k)$ |
| Normalized sample power | $I^2+Q^2$ |
| RMS EVM | $\sqrt{\sum|r-s|^2/\sum|s|^2}$ after stated corrections |
| PAPR | $\max|x|^2/\mathrm{mean}(|x|^2)$ in linear units |
| FFT spacing | $f_s/N$ Hz for N samples and sample rate $f_s$ |
| OFDM useful time | $1/\Delta f$ seconds |
| One RB | $12\Delta f$ Hz |
| Doppler | $v_{\mathrm{closing}} f_c/c$ Hz to first order |
| Ideal information rate | $B\log_2(1+\mathrm{SNR})$ bit/s |
| Efficiency | Distinct delivered payload bits divided by scheduled RB-symbols including retries |

## Numbers worth remembering

- +3.01 dB doubles power. +6.02 dB doubles voltage at fixed impedance. +10 dB multiplies power by ten.
- 0 dBm is 1 mW. 23 dBm is about 200 mW. 30 dBm is 1 W.
- At 2 GHz, wavelength is about 15 cm. One microsecond of free-space travel is about 300 m.
- At 15 kHz spacing an RB spans 180 kHz. Ten RBs at 290 K and 5 dB NF give approximately −106.45 dBm noise using the rounded density.

## Glossary

**ACLR** — Adjacent channel leakage ratio. A filtered wanted-to-adjacent power ratio.

**ADC / DAC** — Analog-to-digital and digital-to-analog converters. The boundaries between continuous hardware signals and digital samples.

**AGC** — Automatic gain control. Adjusts receiver gain to use converter range.

**BLER** — Block error rate. Specify whether the denominator counts first attempts, all attempts or complete HARQ sequences.

**BSR** — Buffer status report. A MAC indication of queued uplink data by logical channel group.

**CP** — Cyclic prefix. A repeated tail used as a guard before an OFDM symbol.

**CQI / CSI** — Channel quality indicator and channel state information. CQI is one possible part of a CSI report.

**CRC** — Cyclic redundancy check. Used here to detect decoding errors.

**dB / dBi / dBm** — A logarithmic ratio, directional antenna gain relative to isotropic, and power referenced to one milliwatt.

**DCI** — Downlink control information. Can convey scheduling and power-control commands.

**DFT / FFT** — Discrete Fourier transform and an efficient family of algorithms for computing it. The inverse maps bins to time samples.

**DM-RS** — Demodulation reference signal. Known symbols used to estimate the channel for demodulation.

**EIRP** — Equivalent isotropically radiated power in a stated direction.

**EVM** — Error vector magnitude. Normalized residual between measured and reference symbols.

**gNB / eNB** — NR and LTE base stations respectively.

**HARQ** — Hybrid automatic repeat request. Combines coding with further transmissions and receiver evidence retention.

**I/Q** — In-phase and quadrature coordinates of complex samples.

**INR** — Interference-to-noise power ratio.

**LDPC** — Low-density parity-check coding, used for NR shared-channel data.

**LLR** — Log-likelihood ratio. Check which bit value receives a positive sign.

**LNA / PA** — Low-noise amplifier at the receiver and power amplifier at the transmitter.

**MAC / PHY** — Medium access control and physical layer. The scheduler chooses resources and the physical layer maps and decodes the waveform.

**MCS** — Modulation and coding scheme. Interpretation requires the active table.

**MIMO** — Multiple-input multiple-output transmission using multiple antenna ports and receive observations.

**NDI / RV** — New data indicator and redundancy version. Track HARQ generation and which coded positions are conveyed.

**NF** — Noise figure. Receiver SNR degradation in dB for a reference-temperature input.

**NTN** — Non-terrestrial network. May include service and feeder links with different propagation and compensation terms.

**OFDM** — Orthogonal frequency-division multiplexing. Integer-spaced tones are orthogonal over a common useful interval.

**PAPR** — Peak-to-average power ratio. State the observation interval and sampling convention.

**PF** — Proportional fair scheduling. Weighs current opportunity against recent service.

**PH / PHR** — Power headroom and its report. Identify serving cell, power reference and report age.

**PRB / RE** — Physical resource block and resource element. An RE is one subcarrier in one OFDM symbol on a given port. An RB describes frequency width.

**PSD** — Power spectral density. Power per unit bandwidth.

**PUSCH** — Physical uplink shared channel, carrying scheduled uplink data and sometimes control information.

**QPSK / QAM** — Quadrature phase-shift keying and quadrature amplitude modulation. Four QPSK labels carry two coded bits. Square 64-QAM carries six.

**RSRP / RSRQ / RSSI** — Reference signal received power, reference signal received quality and received signal strength indicator. Identify the measurement resource and bandwidth.

**SNR / SINR** — Signal-to-noise and signal-to-interference-plus-noise ratios.

**TA / TPC** — Timing advance and transmit power control.

**TBS** — Transport block size. A scheduled bit count before the physical layer adds the transport block CRC.

**UE** — User equipment, such as a handset or modem.

## Specifications and textbooks

Use the link matching the question. These editions are reading anchors from several releases. Check the negotiated release, active configuration and applicable change requests for implementation work.

- For waveform mapping start with TS 38.211 sections 4–6. For coding and rate matching see TS 38.212 section 5.
- For power control see TS 38.213 section 7. For TBS and MCS procedures see TS 38.214 sections 5–6. For MAC reporting see TS 38.321 section 5.4.
- For reference signal measurements see TS 38.215 section 5. Use TS 38.101-1 for the FR1 transmitter test context. For NTN architecture start with TS 38.300.
- For derivations read Tse and Viswanath on fading, diversity, capacity and spatial multiplexing. Smith is a practical companion for discrete-time signals.

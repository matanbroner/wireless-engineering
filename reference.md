## First five minutes

1. Decide what got worse. For a first-attempt block error rate (BLER), divide the number of failed first transmissions by all first transmissions in the same interval. A block that succeeds on retry still counts as a first-attempt failure. For goodput, count its payload once. Final discards, airtime efficiency and missed deadlines each need their own count.
2. Find the same transmission in both logs. Match the carrier, cell, direction and phone (UE), then the slot, symbol range and numerology. Keep separate times for the measurement, the grant taking effect, the decoder result and the report arriving. A fresh log entry can describe an old measurement.
3. Follow the power from the command through the applicable limit to the measured output. Identify where the measurement was taken (the reference plane). Match the calibration, bandwidth, automatic gain control (AGC) state, antennas and noise estimator before comparing the same resources.
4. Follow one block through its retries. Record the physical resource blocks (PRBs), layer count, waveform, modulation and coding scheme (MCS) table and index, and transport block size (TBS). Use the HARQ process, new data indicator (NDI), redundancy version (RV) and error check (CRC) to separate new data from retries. Account for padding.
5. Change one thing that could prove your explanation wrong. For example, if you suspect interference from a neighbor, repeat the same grant while the neighbor is quiet. Record what the test rules out. Keep both successes and failures so you can calculate rates.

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

If you have two independent signals in dBm, convert each to milliwatts before adding them. If you have one signal and a gain, add the gain in dB directly to the level in dBm. The noise formulas use bandwidth $B$ in hertz. For a worked example, see [the uplink budget](day-04.html#build-the-uplink-budget).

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

**ACLR** — Adjacent channel leakage ratio. Divide the filtered power in the wanted channel by the filtered power in the neighboring channel. A larger ratio means less relative leakage.

**ADC / DAC** — Analog-to-digital and digital-to-analog converters. The boundaries between continuous hardware signals and digital samples.

**AGC** — Automatic gain control. The receiver adjusts its gain to keep the incoming signal within the converter’s range without wasting too much of that range.

**BLER** — Block error rate. Specify whether the denominator counts first attempts, all attempts or complete HARQ sequences.

**BSR** — Buffer status report. A MAC indication of queued uplink data by logical channel group.

**CP** — Cyclic prefix. A repeated tail used as a guard before an OFDM symbol.

**CQI / CSI** — Channel quality indicator and channel state information. CQI is one possible part of a CSI report.

**CRC** — Cyclic redundancy check. Used here to detect decoding errors.

**dB / dBi / dBm** — A decibel (dB) expresses a ratio. Antenna gain in dBi compares one direction with an antenna that radiates equally in every direction. A power level in dBm uses 1 mW as its reference. See [the power conversions](day-01.html#from-dbm-to-milliwatts).

**DCI** — Downlink control information. The base station can use it to tell a phone when and where to transmit and how to adjust power.

**Decimation** — Reducing the sample rate by keeping one sample out of each group. Filter first to prevent unwanted frequencies from folding into the band you keep.

**DFT / FFT** — Discrete Fourier transform and an efficient family of algorithms for computing it. The inverse maps bins to time samples.

**DM-RS** — Demodulation reference signal. Known symbols used to estimate the channel for demodulation.

**EIRP** — Equivalent isotropically radiated power in a stated direction.

**EVM** — Error vector magnitude. The RMS distance between measured and intended signal points relative to the RMS length of the intended points. Check which corrections were applied before measuring.

**gNB / eNB** — The base stations in 5G New Radio (NR) and LTE, respectively.

**Goodput** — New payload bits successfully delivered per second. Count a payload only once, no matter how many tries it took.

**Grant** — The radio resources assigned for a transmission, including when it takes place and which frequencies it uses.

**HARQ** — Hybrid automatic repeat request. A receiver can keep evidence from a failed decoding attempt and combine it with evidence from another transmission of the same block.

**I/Q** — In-phase and quadrature. Together they locate a sample on a plane. The distance from the origin gives its amplitude and the angle gives its phase.

**IFFT** — Inverse fast Fourier transform. Converts the values in frequency bins into a sequence of time samples.

**INR** — Interference-to-noise power ratio.

**LDPC** — Low-density parity-check coding, used for NR shared-channel data.

**LLR** — Log-likelihood ratio. Check which bit value receives a positive sign.

**LNA / PA** — Low-noise amplifier at the receiver and power amplifier at the transmitter.

**LTE / NR** — Long Term Evolution and New Radio. These are the radio technologies discussed here for 4G and 5G, respectively.

**MAC / PHY** — Medium access control and physical layer. The scheduler chooses resources and the physical layer maps and decodes the waveform.

**MCS** — Modulation and coding scheme. Interpretation requires the active table.

**MIMO** — Multiple-input multiple-output transmission using multiple antenna ports and receive observations.

**NDI / RV** — New data indicator and redundancy version. The first helps distinguish a new block from a retry on the same HARQ process. The second helps identify which coded bits the transmitter sent.

**NF** — Noise figure. Receiver SNR degradation in dB for a reference-temperature input.

**NTN** — Non-terrestrial network. A satellite system may include a service link to the phone and a feeder link to a ground station. Each leg can need its own timing and frequency corrections.

**Numerology** — The choice of subcarrier spacing and associated symbol timing. In NR, the index μ sets the spacing to $15\times 2^\mu$ kHz.

**OFDM** — Orthogonal frequency-division multiplexing. The transmitter sends many tones at once. Over the useful symbol interval each other tone cancels when the receiver measures one tone, provided the timing and frequency assumptions hold.

**PAPR** — Peak-to-average power ratio. State the observation interval and sampling convention.

**PF** — Proportional fair scheduling. Weighs current opportunity against recent service.

**PH / PHR** — Power headroom and power headroom report. For the Type 1 example, subtract the power the grant calls for from the applicable limit. Check which cell and grant the value describes and how old it is.

**Pilot** — A known signal the receiver can use to measure how the channel changes a transmission.

**PRB / RE** — Physical resource block and resource element. A resource block (RB) spans twelve adjacent subcarriers in frequency. An RE occupies one subcarrier for one OFDM symbol on a given port. An RB-symbol counts one RB for one symbol interval.

**PSD** — Power spectral density. Power per unit bandwidth.

**PUSCH** — Physical uplink shared channel, carrying scheduled uplink data and sometimes control information.

**QPSK / QAM** — Quadrature phase-shift keying and quadrature amplitude modulation. Four QPSK labels carry two coded bits. Square 64-QAM carries six.

**RMS** — Root mean square. Square the values, average the squares and take the square root. Positive and negative samples contribute equally.

**RF** — Radio frequency. In a hardware diagram the RF path handles the signal at the frequencies used over the air.

**RSRP / RSRQ / RSSI** — Reference signal received power, reference signal received quality and received signal strength indicator. RSRP measures a known signal. RSSI includes other signals and noise in the measurement window. RSRQ relates the two using the measurement width. See [the receiver measurements](day-07.html).

**Slot** — A scheduling interval made up of consecutive symbol periods. Its length in NR depends on numerology.

**SNR / SINR** — Signal-to-noise and signal-to-interference-plus-noise ratios. Compare powers over the same time interval and bandwidth. For SINR, add interfering power to noise power in linear units before dividing.

**Subcarrier** — One of the individual tones that share the bandwidth of an OFDM transmission.

**TA / TPC** — Timing advance and transmit power control.

**TBS** — Transport block size. A scheduled bit count before the physical layer adds the transport block CRC.

**UE** — User equipment, such as a handset or modem.

**Uplink / downlink** — The uplink carries transmissions from the device to the base station. The downlink runs in the other direction.

## Specifications and textbooks

The links below cover several releases. Choose the procedure you’re investigating, then check which release and configuration the equipment uses and whether any applicable change requests affect that procedure.

- For waveform mapping start with TS 38.211 sections 4–6. For coding and rate matching see TS 38.212 section 5.
- For power control see TS 38.213 section 7. For TBS and MCS procedures see TS 38.214 sections 5–6. For MAC reporting see TS 38.321 section 5.4.
- For reference signal measurements see TS 38.215 section 5. Use TS 38.101-1 for the FR1 transmitter test context. For NTN architecture start with TS 38.300.
- For derivations read Tse and Viswanath on fading, diversity, capacity and spatial multiplexing. Smith is a practical companion for discrete-time signals.

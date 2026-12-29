## First five minutes

Suppose an upload got slower overnight. Before changing a power limit or a scheduling threshold, pick one block that failed and a comparable one that got through. Follow both from the grant to the decoder. A surprising number of disagreements between logs disappear once you’re looking at the same transmission.

1. **Decide what got worse.** For the first-attempt block error rate (BLER), divide the number of failed first transmissions by the total number of first transmissions in the same interval. A block that succeeds on retry still counts as a first-attempt failure. For goodput you count its payload once. Keep separate counts for final discards, airtime used and deadlines missed.
2. **Match the records.** Find the carrier, cell, direction and phone (UE) in both logs. Within that stream, line up the slot, symbol range and subcarrier spacing. Write down when the radio made the measurement, when the grant took effect, when the decoder finished and when the report arrived. A fresh log entry can describe a measurement that’s already several slots old.
3. **Find the power meter.** Start with the requested transmit power. Did the applicable limit change it? Where did you measure the actual output? That point is the *reference plane*. To compare two readings, match the bandwidth, calibration, automatic gain control (AGC) state, antenna selection and method for estimating noise.
4. **Follow the retries.** Record the physical resource blocks (PRBs), layer count, waveform, modulation and coding scheme (MCS) table and index, and transport block size (TBS). The HARQ process, new data indicator (NDI), redundancy version (RV) and error check (CRC) help you tell a new block from a repeat. Check how much of each grant the phone filled with padding.
5. **Give your explanation a chance to fail.** If you suspect a neighboring transmitter, repeat the same grant while the neighbor is quiet. What would you conclude if the errors continued? Keep the successful attempts in the trace too. You’ll need them to calculate rates.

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

Adding a gain to a signal? Add the gain in dB directly to the level in dBm. Combining two independent signals? Convert each reading to milliwatts before adding them. The noise formulas take bandwidth $B$ in hertz. You can follow the units through [a complete uplink budget](day-04.html#build-the-uplink-budget).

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

**ADC / DAC** — Analog-to-digital and digital-to-analog converters. An ADC samples an analog signal and turns each reading into a number. A DAC takes numbers and produces an analog signal.

**AGC** — Automatic gain control. The receiver turns the gain up for a weak signal and down for a strong one to make good use of the converter’s range.

**BLER** — Block error rate. Specify whether the denominator counts first attempts, all attempts or complete HARQ sequences.

**BSR** — Buffer status report. The phone tells the base station how much uplink data is waiting in each logical channel group.

**CP** — Cyclic prefix. The transmitter copies the end of an OFDM symbol to the front so that a short echo still contributes samples from the same symbol.

**CQI / CSI** — Channel quality indicator and channel state information. A CSI report may include a CQI, which tells the base station what data format the phone estimates it could decode under specified conditions.

**CRC** — Cyclic redundancy check. The receiver checks a short value calculated from the bits to detect decoding errors.

**dB / dBi / dBm** — A decibel (dB) expresses a ratio. Antenna gain in dBi compares one direction with an antenna that radiates equally in every direction. A power level in dBm uses 1 mW as its reference. See [the power conversions](day-01.html#from-dbm-to-milliwatts).

**DCI** — Downlink control information. The base station can use it to tell a phone when and where to transmit and how to adjust power.

**Decimation** — Reducing the sample rate by keeping one sample out of each group. Filter first to prevent unwanted frequencies from folding into the band you keep.

**DFT / FFT** — A discrete Fourier transform (DFT) takes a block of samples and measures its frequency components. A fast Fourier transform (FFT) computes the same result efficiently. The inverse maps the frequency bins back to time samples.

**DM-RS** — Demodulation reference signal. The receiver knows what these symbols should look like and uses the difference to estimate how the channel changed them.

**EIRP** — Equivalent isotropically radiated power. How much power would an ideal antenna radiating equally in every direction need to match the signal in the direction you’re measuring?

**EVM** — Error vector magnitude. Measure the distance between each received point and its intended position. Divide the root mean square (RMS) of those distances by the RMS length of the intended points. Check which corrections the instrument applied first.

**gNB / eNB** — The base stations in 5G New Radio (NR) and LTE, respectively.

**Goodput** — New payload bits successfully delivered per second. Count a payload only once, no matter how many tries it took.

**Grant** — The radio resources assigned for a transmission, including when it takes place and which frequencies it uses.

**HARQ** — Hybrid automatic repeat request. A receiver can keep evidence from a failed decoding attempt and combine it with evidence from another transmission of the same block.

**I/Q** — In-phase and quadrature. Together they locate a sample on a plane. The distance from the origin gives its amplitude and the angle gives its phase.

**IFFT** — Inverse fast Fourier transform. Converts the values in frequency bins into a sequence of time samples.

**INR** — Interference-to-noise power ratio. At 0 dB the interference contributes as much power as the noise.

**LDPC** — Low-density parity-check coding, used for NR shared-channel data.

**LLR** — Log-likelihood ratio. Its sign tells you which bit the observation favors and its magnitude tells you how strongly. Check which bit the implementation calls positive.

**LNA / PA** — Low-noise amplifier at the receiver and power amplifier at the transmitter.

**LTE / NR** — Long Term Evolution and New Radio. These are the radio technologies discussed here for 4G and 5G, respectively.

**MAC / PHY** — Medium access control and physical layer. The MAC scheduler assigns the resources. The physical layer turns bits into a waveform and recovers bits at the other end.

**MCS** — Modulation and coding scheme. To turn a logged index into a modulation order and code rate, find out which table the scheduler used.

**MIMO** — Multiple-input multiple-output. A radio with several transmit and receive antennas can sometimes send several data streams on the same frequencies at once.

**NDI / RV** — New data indicator and redundancy version. The first helps distinguish a new block from a retry on the same HARQ process. The second helps identify which coded bits the transmitter sent.

**NF** — Noise figure. How many decibels of signal-to-noise ratio the receiver costs you with an input source at the reference temperature of 290 K.

**NTN** — Non-terrestrial network. A satellite system may include a service link to the phone and a feeder link to a ground station. Each leg can need its own timing and frequency corrections.

**Numerology** — The choice of subcarrier spacing and associated symbol timing. In NR, the index μ sets the spacing to $15\times 2^\mu$ kHz.

**OFDM** — Orthogonal frequency-division multiplexing. The transmitter sends many tones together. When timing and frequency align, the receiver can measure any one tone over the useful symbol interval and the contributions from the others cancel.

**PAPR** — Peak-to-average power ratio. State the observation interval and sampling convention.

**PF** — Proportional fair scheduling. A phone gets a high score when the rate it could achieve now is high compared with its own recent average.

**PH / PHR** — Power headroom and power headroom report. For the Type 1 example, subtract the power the grant calls for from the applicable limit. Check which cell and grant the value describes and how old it is.

**Pilot** — A known signal the receiver can use to measure how the channel changes a transmission.

**PRB / RE** — Physical resource block and resource element. A resource block (RB) spans twelve adjacent subcarriers in frequency. An RE occupies one subcarrier for one OFDM symbol on a given port. An RB-symbol counts one RB for one symbol interval.

**PSD** — Power spectral density. Power per unit bandwidth.

**PUSCH** — Physical uplink shared channel, carrying scheduled uplink data and sometimes control information.

**QPSK / QAM** — Quadrature phase-shift keying and quadrature amplitude modulation. Each QPSK symbol picks one of four points and carries two coded bits. One 64-QAM symbol picks one of 64 points and carries six.

**RMS** — Root mean square. Square the values, average the squares and take the square root. Positive and negative samples contribute equally.

**RF** — Radio frequency. In a hardware diagram the RF path handles the signal at the frequencies used over the air.

**RSRP / RSRQ / RSSI** — Reference signal received power, reference signal received quality and received signal strength indicator. RSRP measures a known signal. RSSI includes other signals and noise in the measurement window. RSRQ relates the two using the measurement width. See [the receiver measurements](day-07.html).

**Slot** — A scheduling interval made up of consecutive symbol periods. Its length in NR depends on numerology.

**SNR / SINR** — Signal-to-noise and signal-to-interference-plus-noise ratios. Compare powers over the same time interval and bandwidth. For SINR, add interfering power to noise power in linear units before dividing.

**Subcarrier** — One of the individual tones that share the bandwidth of an OFDM transmission.

**TA / TPC** — Timing advance and transmit power control. The first adjusts when the phone starts transmitting. The second adjusts how much power it requests.

**TBS** — Transport block size. A scheduled bit count before the physical layer adds the transport block CRC.

**UE** — User equipment, such as a handset or modem.

**Uplink / downlink** — The uplink carries transmissions from the device to the base station. The downlink runs in the other direction.

## Specifications and textbooks

Start with the procedure you’re trying to reproduce. The links here span several releases, so check which version and configuration your equipment uses and whether later change requests affect that procedure.

- **From bits to air.** TS 38.212 section 5 covers coding and rate matching. TS 38.211 sections 4–6 describe how the signal fits on the radio grid.
- **At the scheduler.** Look up power control in TS 38.213 section 7 and the transport block size and MCS procedures in TS 38.214 sections 5–6. For MAC reporting, see TS 38.321 section 5.4.
- **At the instruments.** TS 38.215 section 5 defines reference signal measurements. TS 38.101-1 gives the test context for a transmitter in frequency range 1 (FR1).
- **For a satellite link.** Start with the non-terrestrial network architecture in TS 38.300.
- **For the derivations.** Tse and Viswanath cover fading, diversity, capacity and spatial multiplexing. Smith is a useful companion when you’re working with a buffer of discrete samples.

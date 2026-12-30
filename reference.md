## First five minutes

Suppose a file takes twice as long to upload as it did yesterday. The application sees a stream of bytes. The radio sends that stream in chunks called *transport blocks*. An unsuccessful attempt can cost time even when every byte eventually gets through.

To follow one block across a cellular link, start with the base station. Its scheduling software tells the phone when to send and which frequencies to use. That assignment is the *grant*. At the other end of the transmission, the base station’s decoder tries to recover the bits and checks the result for errors. [Chapter 32](day-32.html) shows what the receiver can keep if it needs another try.

Pick a block that failed and a similar one that got through. Use the following steps to compare their records. The [glossary](#glossary) explains the abbreviations commonly used in radio logs.

1. **Decide what got worse.** For the first-attempt block error rate (BLER), divide the number of failed first transmissions by the total number of first transmissions in the same interval. A block that succeeds on retry still counts as a first-attempt failure. For goodput you count its payload once. Keep separate counts for final discards, airtime used and deadlines missed.
2. **Match the records.** Find the same phone, serving cell, frequency band and direction in both logs. Narrow the search to the same time interval (slot) and frequencies (physical resource blocks, or PRBs). If the transmissions occupy only part of a slot, check the symbol numbers too. [Chapter 21](day-21.html) shows how to convert those numbers to times. A fresh log entry can describe a measurement that’s already several slots old.
3. **Find the power meter.** Start with the requested transmit power. Did the applicable limit change it? Where did you measure the actual output? That point is the *reference plane*. To compare two readings, match the bandwidth, calibration, automatic gain control (AGC) state, antenna selection and method for estimating noise.
4. **Follow the retries.** Match attempts using the retry process number (HARQ process ID) and the flag that changes for new data (NDI). Record the result of each error check (CRC) and which coded bits the phone sent (redundancy version, RV). Compare the number of parallel streams, the waveform, the data format (MCS table and index) and the transport block size (TBS). How much of each block was padding?
5. **Give your explanation a chance to fail.** If you suspect a neighboring transmitter, repeat the same grant while the neighbor is quiet. What would you conclude if the errors continued? Keep the successful attempts in the trace too. You’ll need them to calculate rates.

| Symptom | Compare next | Chapter |
|:---|:---|:---:|
| Idle power doubles | Power per hertz, sample weights and receiver gain | [37](day-37.html) |
| Transmit power stops rising | Requested power, maximum and actual output | [29](day-29.html) |
| Phone runs out of power | Age of the power report and change in bandwidth | [30](day-30.html) |
| Spectrum looks reversed | Order of the two sample coordinates, I and Q | [9](day-09.html) |
| Errors near one edge of the band | Estimated and actual signal at nearby frequencies | [25](day-25.html) |
| Bursts of failed blocks | Other transmissions on the same frequencies at the same time | [6](day-06.html) |
| Errors at high power | Reduce power before and after the amplifier in separate tests | [38](day-38.html) |
| Idle radio with data waiting | Retry processes still waiting for feedback | [32](day-32.html) |
| Upload slows as a satellite passes overhead | Antenna pointing and rate of frequency change | [34](day-34.html) |
| More bandwidth, lower efficiency | New bytes delivered per unit of time and bandwidth | [39](day-39.html) |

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

**Amplitude** — For a steady tone, the height from the middle of the wave to a peak. Compare [three waves](day-01.html#fig-cycles) with different heights and frequencies.

**Bandwidth** — The difference between the highest and lowest frequencies in a band. A receiver listening from 900 to 905 MHz covers 5 MHz. Try [moving the band or making it wider](day-01.html#lab-2).

**Base station** — The network equipment that sends radio signals to nearby devices and receives their transmissions. One base station can serve several cells.

**BLER** — Block error rate. The fraction of blocks the receiver fails to decode. Count first attempts, all attempts or blocks still missing after all retries, and specify which you used.

**BSR** — Buffer status report. The phone tells the base station how much uplink data is waiting in each logical channel group.

**Carrier** — A radio wave around whose frequency the transmitter places a signal. In a cellular log, a carrier can also refer to the whole band used for that signal.

**Cell** — A part of a mobile network with its own radio identity. A phone can move between cells as it travels. Nearby cells can use the same frequencies.

**Channel** — The path from a transmitter to a receiver, including effects such as echoes and fading. In a name like “physical uplink shared channel” the word instead means a set of radio resources used for a particular purpose.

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

**Frequency** — How many complete cycles pass a point in one second. One cycle per second is one hertz (Hz). [Count the cycles](day-01.html#frequency).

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

**MAC / PHY** — Medium access control and physical layer. MAC organizes access to the shared radio channel. The physical layer turns bits into a waveform and recovers bits at the other end.

**MCS** — Modulation and coding scheme. A choice of how many coded bits each symbol carries and how much redundancy protects the data. To interpret a logged index, find out which table the scheduler used.

**MIMO** — Multiple-input multiple-output. A radio with several transmit and receive antennas can sometimes send several data streams on the same frequencies at once.

**Modulation** — Representing information by changing a property of a wave, such as its amplitude or phase. See [how bits select a point on a plot](day-12.html).

**NDI / RV** — New data indicator and redundancy version. The first helps distinguish a new block from a retry on the same HARQ process. The second helps identify which coded bits the transmitter sent.

**NF** — Noise figure. How many decibels of signal-to-noise ratio the receiver costs you with an input source at the reference temperature of 290 K.

**NTN** — Non-terrestrial network. A satellite system may include a service link to the phone and a feeder link to a ground station. Each leg can need its own timing and frequency corrections.

**Numerology** — The choice of subcarrier spacing and associated symbol timing. In NR, the index μ sets the spacing to $15\times 2^\mu$ kHz.

**OFDM** — Orthogonal frequency-division multiplexing. The transmitter sends many tones together. When timing and frequency align, the receiver can measure any one tone over the useful symbol interval and the contributions from the others cancel.

**PAPR** — Peak-to-average power ratio. State the observation interval and sampling convention.

**PF** — Proportional fair scheduling. A phone gets a high score when the rate it could achieve now is high compared with its own recent average.

**PH / PHR** — Power headroom and power headroom report. For the Type 1 example, subtract the power the grant calls for from the applicable limit. Check which cell and grant the value describes and how old it is.

**Phase** — Where a wave is in its cycle relative to a reference. A quarter of a turn is 90°. See how [two waves add or cancel](day-03.html#fig-addition).

**Pilot** — A known signal the receiver can use to measure how the channel changes a transmission.

**PRB / RE** — Physical resource block and resource element. A resource block (RB) spans twelve adjacent subcarriers in frequency. An RE occupies one subcarrier for one OFDM symbol on a given port. An RB-symbol counts one RB for one symbol interval.

**PSD** — Power spectral density. Power per unit bandwidth.

**PUSCH** — Physical uplink shared channel, carrying scheduled uplink data and sometimes control information.

**QPSK / QAM** — Quadrature phase-shift keying and quadrature amplitude modulation. Each QPSK symbol picks one of four points and carries two coded bits. One 64-QAM symbol picks one of 64 points and carries six.

**RMS** — Root mean square. Square the values, average the squares and take the square root. Positive and negative samples contribute equally.

**RF** — Radio frequency. In a hardware diagram the RF path handles the signal at the frequencies used over the air.

**RSRP / RSRQ / RSSI** — Reference signal received power, reference signal received quality and received signal strength indicator. RSRP measures a known signal. RSSI includes other signals and noise in the measurement window. RSRQ relates the two using the measurement width. See [the receiver measurements](day-07.html).

**Scheduler** — Software that decides which devices may transmit, when and on which frequencies. [Chapter 33](day-33.html) compares ways to divide the available time between two phones.

**Slot** — A scheduling interval made up of consecutive symbol periods. Its length in NR depends on numerology.

**SNR / SINR** — Signal-to-noise and signal-to-interference-plus-noise ratios. Compare powers over the same time interval and bandwidth. For SINR, add interfering power to noise power in linear units before dividing.

**Subcarrier** — One of the individual tones that share the bandwidth of an OFDM transmission.

**Symbol** — One choice from a set of possible signals. Four choices can encode two bits. In the phrase “OFDM symbol,” the term refers to a whole interval during which many tones can each carry a choice.

**TA / TPC** — Timing advance and transmit power control. The first adjusts when the phone starts transmitting. The second adjusts how much power it requests.

**Tone** — A wave that repeats smoothly at a single frequency. A receiver can pick out [two tones](day-01.html#fig-together) from a single voltage recording.

**Transport block / TBS** — A chunk of data handed to the physical layer for transmission. The transport block size counts its bits before the physical layer adds the error check.

**UE** — User equipment, such as a handset or modem.

**Uplink / downlink** — The uplink carries transmissions from the device to the base station. The downlink runs in the other direction.

**Wavelength** — The distance a wave travels during one cycle. Divide the speed of the wave by its frequency. At 2 GHz in free space, [one wavelength](day-03.html#beamwidth-and-pointing) is about 15 cm.

## Specifications and textbooks

The group that writes the LTE and 5G standards, 3GPP, divides them into technical specifications (TS). In a reference such as “TS 38.211 section 5,” the number 38.211 identifies a document and 5 is a section inside it. These links span several releases. To reproduce a particular device’s behavior, check which version and options it implements.

- **From bits to air.** TS 38.212 section 5 covers coding and rate matching. TS 38.211 sections 4–6 describe how the signal fits on the radio grid.
- **At the scheduler.** Look up power control in TS 38.213 section 7 and the transport block size and MCS procedures in TS 38.214 sections 5–6. For MAC reporting, see TS 38.321 section 5.4.
- **At the instruments.** TS 38.215 section 5 defines reference signal measurements. TS 38.101-1 gives the test context for a transmitter in frequency range 1 (FR1).
- **For a satellite link.** Start with the non-terrestrial network architecture in TS 38.300.
- **For the derivations.** Tse and Viswanath cover fading, diversity, capacity and spatial multiplexing. Smith is a useful companion when you’re working with a buffer of discrete samples.

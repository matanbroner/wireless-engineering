*From decibels to the physical layer of LTE and 5G*

[Start with Chapter 1](day-01.html) · [Experiment index](labs.html) · [List of figures](figures.html) · [Field reference](reference.html)

## Preface

Consider a phone halfway through uploading a photograph. Its software has a queue of bytes waiting to go. At the other end of the radio link a base station has a queue of bytes it has accepted. In between, for a brief time, the photograph exists on the air as a changing electric field.

@figure uplink The path of one upload. The receiver has to infer the transmitted bits from a wave that has lost power and picked up noise along the way.

If you could pause the upload, what would you find at each point? At the phone you could count the bytes the scheduler has allowed it to send. At the antenna you could measure power. Inside the receiver you could inspect a sequence of signed numbers, two per sample. None of those observations alone would tell you whether the photograph arrived intact.

One question connects them. Suppose the base station gives the phone four times as much spectrum. In the example we’ll study, the phone delivers more bytes, more of its transmissions fail on the first attempt, and each unit of spectrum carries less useful data. The explanation starts with how the phone divides its power. In [Chapter 39](day-39.html) we’ll return to the same upload and work out whether the change helps the other people using the cell.

If you’ve written software but never worked with a radio, start here. A **base station** coordinates the phones it serves. A transmission from a phone to the base station travels on the **uplink**. Traffic in the other direction uses the **downlink**. Both LTE and 5G New Radio (NR) have to solve the same problem. How can many devices share a limited range of frequencies?

You’ll use ratios and a little algebra. We’ll work through logarithms and complex numbers when we need them. If a label on a plot is unfamiliar, the [glossary](reference.html#glossary) gives you a quick way back into the discussion.

The first five chapters follow power from the transmitter to the receiver. When we get to [sampling](day-08.html), we change perspective and ask what the receiver can learn from a finite list of numbers. Those numbers lead to [modulation](day-12.html) and [OFDM](day-19.html), the connection between a block of bits and a waveform. The later chapters put the pieces back together in a [scheduler](day-33.html) and a [working simulation](day-40.html).

## How to use the book

Set aside 15–20 minutes for a chapter. Before moving a slider, guess which way the result will go. Even a guess about the direction gives you something to check. If the plot surprises you, change just one input and see where your prediction stops working.

You can do every experiment in your phone’s browser. The Python 3 examples are optional, self-contained and use only the standard library. From Chapter 6 on, the plots use values calculated by that Python when the book is built. Tap a point to inspect it or swap the axes to see what happens as the other input changes.

Try the questions before opening the worked answers. When you can explain a result and say what evidence would change your mind, mark the chapter complete. Only you can mark it complete, and your checks stay in this browser.

If you’re debugging a live issue, try the [diagnostic checklist](reference.html#first-five-minutes), the cases on [noise](day-37.html) and [distortion](day-38.html), or the [uplink simulator](day-40.html). Each experiment leaves some details out so you can isolate one effect. For a real modem, compare its trace with the specification release and configuration it uses.

## Contents

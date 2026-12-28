*From decibels to the physical layer of LTE and 5G*

[Start with Chapter 1](day-01.html) · [Experiment index](labs.html) · [Field reference](reference.html)

## Preface

A phone is uploading a file. The base station gives it four times as much room on the air. The phone sends more bytes, but the receiver has trouble decoding more of the transmissions. By the end of the upload, the network has delivered fewer useful bits per slice of spectrum.

Would you ship that change? It depends on who else needed the airtime and how often the phone had to try again. We’ll follow that upload from the software that assigns radio resources to the signal at the antenna and back to the bytes the receiver accepts. In [Chapter 39](day-39.html), you’ll have the numbers to make the call.

If you’ve written software but never worked with a radio, start here. A **base station** coordinates the phones it serves. A transmission from a phone to the base station travels on the **uplink**. Traffic in the other direction uses the **downlink**. Both LTE and 5G New Radio (NR) have to solve the same problem. How can many devices share a limited range of frequencies?

You’ll use ratios and a little algebra. We’ll work through logarithms and complex numbers when we need them. If a label on a plot is unfamiliar, the [glossary](reference.html#glossary) gives you a quick way back into the discussion.

## How to use the book

Set aside 15–20 minutes for a chapter. Before moving a slider, guess which way the result will go. Even a guess about the direction gives you something to check. If the plot surprises you, change just one input and see where your prediction stops working.

You can do every experiment in your phone’s browser. The Python 3 examples are optional, self-contained and use only the standard library. From Chapter 6 on, the plots use values calculated by that Python when the book is built. Tap a point to inspect it or swap the axes to see what happens as the other input changes.

Try the questions before opening the worked answers. When you can explain a result and say what evidence would change your mind, mark the chapter complete. Only you can mark it complete, and your checks stay in this browser.

If you’re debugging a live issue, try the [diagnostic checklist](reference.html#first-five-minutes), the cases on [noise](day-37.html) and [distortion](day-38.html), or the [uplink simulator](day-40.html). Each experiment leaves some details out so you can isolate one effect. For a real modem, compare its trace with the specification release and configuration it uses.

## Contents

*From decibels to the physical layer of LTE and 5G*

[Start with Chapter 1](day-01.html) · [Experiment index](labs.html) · [List of figures](figures.html) · [Field reference](reference.html)

## Preface

Suppose you change a few lines of code in the scheduler, the part of a base station that decides which phone can transmit and on which frequencies. A phone uploading a photograph can now use four times as much spectrum. You run the test again. In the same stretch of time, the phone gets more of the picture through.

There’s just one awkward number in the results. The fraction of transmissions that fail on the first try has jumped from 5% to 35%. Would you ship the change?

It’s a surprisingly hard call to make from either end of the link. At the phone you can watch bytes leave a queue. At the base station you can count the ones that arrived intact. In between, for a fraction of a second, part of the photograph is traveling through the air as a changing electric field.

@figure uplink Follow a few bytes of the photograph from left to right. By the time the wave reaches the base station, it’s so faint that the receiver has to pick it out of the noise.

If you’re comfortable with the queues and a little less sure about the electric field, this book is for you. The trip our photograph makes, from phone to base station, is the **uplink**. The reply travels on the **downlink**. In LTE and 5G New Radio (NR), the base station has to decide how to share a limited range of frequencies among all those phones.

We’ll start with the power available to one phone. Ratios and a little algebra will take us quite far. We’ll work out the logarithms and complex numbers as we need them. In [Chapter 8](day-08.html) a buffer full of numbers turns up in the receiver. How did a wave get into that buffer, and how do we get our bits back out? The answers take us through [modulation](day-12.html) and [OFDM](day-19.html) and eventually back to the [scheduler](day-33.html), where those few lines of code live.

There’s one person missing from the upload test. Someone else may have been waiting to use those same frequencies. In [Chapter 39](day-39.html) we’ll put a second phone in the cell and find out exactly how much traffic it takes to change our recommendation. In the [final chapter](day-40.html) you can run the scheduler yourself.

## How to use the book

Allow about 15–20 minutes for a chapter. Before you move a slider, take a guess. Even “that curve ought to be flat” gives you a reason to stop at the first bend and figure out what happened.

Every experiment works in your phone’s browser. If you’re curious about the arithmetic, open **View Python**. The examples run with Python 3 and its standard library. From Chapter 6 onward, the plots use numbers the examples calculated when the book was built. Tap a point to see its inputs in the code, or swap the axes to explore the other variable.

The answers at the end of each chapter stay folded away until you open them. Try explaining one to a colleague, real or imaginary. You decide when to mark a chapter complete, and your checkmarks stay in this browser.

If you came here with a trace open, try the [diagnostic checklist](reference.html#first-five-minutes) or look up a label in the [glossary](reference.html#glossary). The cases on [noise](day-37.html) and [distortion](day-38.html) show how to test an explanation against a measurement. The [uplink simulator](day-40.html) deliberately leaves out some of the messier parts of a real modem. When a detail matters to your trace, check the equipment configuration and the release of the specification it implements.

## Contents

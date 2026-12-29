*How a radio carries data from one computer to another*

[Start with Chapter 1](day-01.html) · [Experiment index](labs.html) · [List of figures](figures.html) · [Field reference](reference.html)

## Preface

Imagine sending a photograph over a cellular network. The first leg of its journey might be just a few hundred meters, from a buffer in the phone to a computer at a nearby cell tower. Before that computer can pass the bytes along, it has to recover them from a radio wave. How?

The phone turns a sequence of bits into small changes in the wave. An antenna at the tower picks up a faint copy, mixed with noise and signals from other transmitters. From this mixture, the receiving computer has to work out which bits the phone sent. Sometimes it gets them wrong.

The radio equipment and computers that connect nearby phones to the network make up a **base station**. The trip from a phone to a base station is the **uplink**. A transmission in the other direction travels on the **downlink**.

@figure uplink Follow the arrows down from the phone’s queue and up to the receiving computer. The shape of the wave carries information about the bits.

This book is for systems programmers who know their way around a buffer or a queue and are curious about what happens between the two antennas. You’ll need a little algebra. We’ll develop the radio concepts, logarithms and complex numbers as we use them. The examples come from LTE and 5G, two generations of cellular networks.

## A faster upload with more errors

Try a small thought experiment. Send the same photograph twice. On the first run the base station can read 95 out of every 100 transmissions on the first try. On the second run it can read only 65. Yet the second upload finishes sooner. How could that be?

On the second run the phone has four times the **bandwidth**, meaning it can use a range of frequencies four times as wide. That gives it room to send more bits in each attempt. But the phone has a limit on how much power it can transmit. Spread that power over a wider range and each part of the signal gets harder to hear.

Now imagine someone nearby trying to send a photograph at the same time. How much longer will that person have to wait? In [Chapter 33](day-33.html) we’ll see how a base station divides time and frequencies among phones. In [Chapter 39](day-39.html) we’ll run the two uploads side by side. The [final simulation](day-40.html) lets you change how much bandwidth a phone gets and watch its queue fill or drain.

## How to use the book

Start with [Chapter 1](day-01.html) to see what happens to the phone’s power when it has four times the bandwidth. [Chapter 8](day-08.html) follows a radio wave into a buffer of numbers. [Chapter 12](day-12.html) shows how the receiver can read bits from those numbers.

Allow about 15–20 minutes for a chapter. Before you move a slider, take a guess. Even “that curve ought to be flat” gives you a reason to stop at the first bend and figure out what happened.

Every experiment works in your phone’s browser. If you’re curious about the arithmetic, open **View Python**. The examples run with Python 3 and its standard library. From Chapter 6 onward, the plots use numbers the examples calculated when the book was built. Tap a point to see its inputs in the code, or swap the axes to explore the other variable.

The answers at the end of each chapter stay folded away until you open them. Try explaining one to a colleague, real or imaginary. You decide when to mark a chapter complete, and your checkmarks stay in this browser.

For a taste of radio debugging, try the case of a [software update that seems to add noise](day-37.html). The [diagnostic checklist](reference.html#first-five-minutes) and [glossary](reference.html#glossary) are handy if you want to look up a measurement as you go.

## Contents

*How a radio carries data from one computer to another*

[Start with Chapter 1](day-01.html) · [Experiment index](labs.html) · [List of figures](figures.html) · [Field reference](reference.html)

## Preface

A phone has a photograph to upload. The first few bits in its buffer are `1 0 1 1`. A computer a few hundred meters away needs to recover those same four bits before it can pass the data along. What could the phone send through the air that the computer would recognize as a one?

With a flashlight, we could agree to turn the light on for a one and leave it off for a zero. We’d also have to agree on a clock. If the light stays on for two seconds, did we send one long one or two short ones?

What plays the part of the light bulb in a phone? A piece of metal called an *antenna*. The phone’s **transmitter** makes electric charges move back and forth in that metal. This motion creates changing electric and magnetic fields that travel outward as a *radio wave*.

When the wave reaches a second antenna, it pushes the charges there back and forth too. A **receiver** can measure the effect as a tiny, changing voltage. To read our four bits, it has to figure out which changes the sender made on purpose.

For this upload the receiver is part of a **base station**, the equipment that connects nearby phones to the network. Engineers call the trip from phone to base station the *uplink*. The return trip is the *downlink*.

@figure uplink Follow the bits down the left side and back up the right. What crosses the gap between the antennas is a wave. The receiving computer has to reconstruct the bytes.

## A faster upload with more errors

Here’s a puzzle we’ll come back to throughout the book. A phone sends a photograph in small chunks. On its first upload, 95 out of every 100 chunks get through on the first try. The rest need another attempt. Change one setting and send the photo again. This time only 65 out of 100 get through on the first try, yet the upload finishes sooner.

What’s missing from the error counts? For a start, we don’t know how many bytes fit in a chunk. To see why a radio might let us send a bigger chunk and make it harder to read, we’ll have to follow the signal from one antenna to the other.

## How to use the book

If you know how a buffer works and can follow a little algebra, you have enough to begin. [Chapter 1](day-01.html) starts with a single bit and two power readings. [Chapter 8](day-08.html) shows how a radio wave ends up as an array of numbers. In [Chapter 12](day-12.html) we’ll recover bits from those numbers. Along the way we’ll see how LTE and 5G, two generations of cellular networks, put these ideas to work.

In [Chapter 39](day-39.html) a second phone joins the upload. Does a faster transfer for one person mean a longer wait for the other? The [final simulation](day-40.html) lets you trace each byte from the moment it enters a queue until it arrives, gets dropped or is still waiting when the clock stops.

Allow about 15–20 minutes for a chapter. Before you move a slider, take a guess. Even “that curve ought to be flat” gives you a reason to stop at the first bend and figure out what happened.

Every experiment works in your phone’s browser. If you’re curious about the arithmetic, open **View Python**. The examples run with Python 3 and its standard library. From Chapter 6 onward, the plots use numbers the examples calculated when the book was built. Tap a point to see its inputs in the code, or swap the axes to explore the other variable.

The answers at the end of each chapter stay folded away until you open them. Try explaining one to a colleague, real or imaginary. You decide when to mark a chapter complete, and your checkmarks stay in this browser.

For a taste of radio debugging, try the case of a [software update that seems to add noise](day-37.html). The [diagnostic checklist](reference.html#first-five-minutes) and [glossary](reference.html#glossary) are handy if you want to look up a measurement as you go.

## Contents

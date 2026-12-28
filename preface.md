*From decibels to the physical layer of LTE and 5G*

[Start with Chapter 1](day-01.html) · [Experiment index](labs.html) · [Field reference](reference.html)

## Preface

A scheduler gives a phone four times as many resource blocks. The phone sends more bytes, the decoder fails more often, and the cell delivers fewer useful bits per resource block. Which engineer is right about the change?

All three observations can be true. By the end of this book you will be able to predict the power change, trace it through the waveform and receiver, and design a comparison that tells you whether the change is worth shipping.

This book is for systems programmers who can follow a packet through a queue but want to understand what happens between an antenna and a decoder. Familiarity with loops, ratios and basic algebra is enough. We introduce logarithms and complex samples as they become useful. You can do the experiments on a phone.

## How to use the book

Allow 15–20 minutes for one chapter. Predict the result before touching a slider. Find a setting that breaks your intuition, then explain why. Each experiment includes standalone Python 3 using the standard library. The controls work directly in the browser. From Chapter 6 onward, the book plots values computed by the accompanying Python at build time. Swap axes to vary the other input, or tap a point to inspect it.

Try the questions with the answers closed. Mark a chapter complete once you can explain the result and name a measurement that might rule out your hypothesis. Your checks stay in this browser. Publishing a chapter never marks it complete.

Working on a live issue? Start with the [diagnostic checklist](reference.html#first-five-minutes), [noise regression](day-37.html), [distortion case](day-38.html) or [uplink simulator](day-40.html). The experiments make simplifying assumptions explicit. Use the applicable release and an implementation-specific trace when checking a real modem.

## Contents

---
layout: archive
title: "How a Breadboard Works"
permalink: /resources/breadboard/
author_profile: true
sitemap: false
description: "Which holes on a breadboard are connected, how to use the power rails, and the common breadboard mistakes that stop student circuits from working."
---

{% include base_path %}
{% include cv-style.html %}
{% include guide-style.html %}

<div class="cv gd" markdown="1">

<a class="gd-back" href="{{ base_path }}/resources/">&larr; Resources</a>
<p class="gd-meta"><span class="gd-tag">Lab tools</span> 5 min read &middot; Dr. Afaque Manzoor</p>

<p class="gd-lead">A breadboard lets you build a circuit without soldering. You push the legs of parts and the ends of wires into its holes, and metal strips under the plastic connect them. Once you know which holes are connected, most first circuits work on the first try.</p>

## Which holes are connected

<figure>
<img src="{{ base_path }}/images/resources/breadboard.svg" alt="Breadboard diagram: the power rail is one long connection, holes a to e in one column are connected, the middle gap separates a to e from f to j">
<figcaption>The connections hidden under a breadboard.</figcaption>
</figure>

A typical breadboard has three kinds of connection:

1. **Terminal strips (the middle area).** Each numbered column has two groups of five holes: a to e, and f to j. The five holes in one group are connected to each other. Nothing else is connected to them unless you add a wire.
2. **The middle gap.** It separates the a to e group from the f to j group. Chips sit across this gap, so that each pin of the chip gets its own group of holes.
3. **Power rails (along the long edges).** Each rail, marked red (+) and blue (&minus;), is one long connection along the board. You connect your battery or the Arduino 5 V and GND to the rails, and then take power from them anywhere along the board.

The holes are 0.1 inch (2.54 mm) apart, which matches the pin spacing of most chips, sensor modules and Arduino headers.

## Building your first circuit

A simple habit makes breadboard circuits much easier to check:

1. Connect the **red rail to +** and the **blue rail to &minus;** (ground) first, before anything else.
2. Place each part so that **each leg goes into a different group** of holes.
3. Use **short wires**, and use the same colors every time: red for power, black or blue for ground, other colors for signals.
4. Build **one part at a time**, and check it works before adding the next part.

For example, to light an LED: run a wire from the red rail to a hole in column 10, put a 220 &Omega; resistor from column 10 to column 14, put the long leg of the LED in column 14 and the short leg in column 15, and run a wire from column 15 to the blue rail. Every connection goes through a group of five holes, and every part bridges two different groups.

<div class="gd-box gd-mistake" markdown="1">
**Common mistake 1: both legs in the same group.** If you put both legs of a resistor or an LED into the same column of five holes, the part is shorted out. Current flows through the metal strip instead of through the part, and the part seems dead. Turn the part so that it bridges two columns.
</div>

<div class="gd-box gd-mistake" markdown="1">
**Common mistake 2: a split power rail.** On some long breadboards, each power rail is cut in the middle. Parts on the left half get power and parts on the right half do not. If half of your circuit is dead, measure the rail voltage at both ends with a multimeter, and add a short jumper wire across the break if needed.
</div>

## What a breadboard is not good for

A breadboard is made for small signal currents: LEDs, sensors, chips and the signal wires to a motor driver. Its spring contacts and thin jumper wires are not meant for the large currents that motors draw. Keep motor power on short, thicker wires straight from the battery to the motor driver, and use the breadboard only for the control signals. The guide on [powering motors safely]({{ base_path }}/resources/motors/) explains how.

Breadboard contacts also wear out. If a circuit works when you press on a part and stops when you let go, move it to fresh holes. Old, loose holes cause more mysterious problems than broken parts do.

## Quick checklist

- Power to the red rail, ground to the blue rail, before anything else
- Every part bridges two different groups of holes
- No part has both legs in the same column of five
- Long boards: check that the rails are not split in the middle
- Motor current stays off the breadboard

{% include guide-more.html %}

</div>

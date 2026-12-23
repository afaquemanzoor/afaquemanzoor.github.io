---
layout: archive
title: "How to Use a Multimeter"
permalink: /resources/multimeter/
author_profile: true
sitemap: false
description: "How to measure voltage, current, resistance and continuity with a digital multimeter, and how to avoid blowing its fuse. A guide for engineering students."
---

{% include base_path %}
{% include cv-style.html %}
{% include guide-style.html %}

<div class="cv gd" markdown="1">

<a class="gd-back" href="{{ base_path }}/resources/">&larr; Resources</a>
<p class="gd-meta"><span class="gd-tag">Lab tools</span> 7 min read &middot; Dr. Afaque Manzoor</p>

<p class="gd-lead">A multimeter is the most useful tool on an electronics bench. It tells you what your circuit is really doing, instead of what you think it is doing. Four measurements cover almost everything students need: voltage, current, resistance and continuity.</p>

## The sockets and the dial

Most digital multimeters have three or four sockets for the test leads:

| Socket | What goes in it | Used for |
| --- | --- | --- |
| COM | The black lead, always | Every measurement |
| V &Omega; (often also mA) | The red lead | Voltage, resistance, continuity, small currents |
| 10A (or A) | The red lead | Large currents only |

The dial selects what you measure. **V with a straight line** (or "DCV") is DC voltage, the one you need for batteries, Arduino boards and most student circuits. **V with a wave** is AC voltage, for wall outlets, which you should not measure as a beginner. **&Omega;** is resistance, the **sound symbol** is continuity, and **A** or **mA** is current.

Some meters choose the range by themselves (auto-ranging). On a manual meter, pick a range just above the value you expect, for example the 20 V range for a 9 V battery. If the display shows "1" or "OL", the value is above the range: turn to a higher range.

<figure>
<img src="{{ base_path }}/images/resources/multimeter.svg" alt="Left: a voltmeter connected across a resistor. Right: an ammeter placed inside the loop of a battery, resistor and LED circuit">
<figcaption>Voltage is measured across a part. Current is measured through the circuit.</figcaption>
</figure>

## Measuring voltage

1. Black lead in COM, red lead in V&Omega;. Dial on DC voltage.
2. Leave the circuit powered and connected.
3. Touch the black probe to the lower-voltage side (usually ground) and the red probe to the point you want to measure.

Voltage is always a difference between two points, so you measure **across** a part, in parallel with it. A useful check: in a single loop, the voltages across all the parts add up to the battery voltage. If a resistor and an LED sit on a 5 V supply, and the LED has 2 V across it, the resistor should show about 3 V.

If the reading is negative, the probes are reversed. Nothing is damaged; swap them.

## Measuring current

Current is different: it must flow **through** the meter.

1. Switch off the power.
2. Move the red lead to the mA socket (or to 10A if you expect more than a few hundred mA, or if you are not sure).
3. Open the circuit at one point, for example by pulling one wire out, and connect the meter into the gap so that the current has to pass through it.
4. Switch the power on and read the current.
5. **Move the red lead back to V&Omega; as soon as you finish.**

The mA socket is protected by a small fuse. On many low-cost meters the 10A socket has no fuse, and the manual allows only short measurements on it. Check your meter's manual.

<div class="gd-box gd-mistake" markdown="1">
**Common mistake: measuring voltage with the lead still in the current socket.** In current mode the meter is almost a short circuit. If you leave the red lead in mA or 10A and then touch a battery to measure its voltage, a large current flows through the meter. At best the fuse blows, and then every current reading shows zero until you replace it. Make it a habit: after every current measurement, put the red lead back in V&Omega;.
</div>

## Measuring resistance

1. Red lead in V&Omega;, dial on &Omega;.
2. **Switch off the power.** A meter measures resistance by sending its own small current, and any other voltage in the circuit ruins the reading or can damage the meter.
3. For an accurate reading, take the part out of the circuit, or lift at least one of its legs. Otherwise you also measure everything connected in parallel with it.
4. Do not hold both metal probe tips with your fingers when measuring large resistances. Your body adds a parallel path and lowers the reading.

Resistors have a tolerance, often 5% or 1%. A 220 &Omega; resistor that reads 216 &Omega; is perfectly fine.

## Checking continuity

Continuity mode beeps when the resistance between the probes is very low. It is the fastest way to find faults with the power off:

- Is this wire really connected from end to end?
- Is the breadboard power rail split in the middle?
- Did a solder joint or a crimped connector fail?
- Are two pins that should be separate accidentally shorted together?

Touch the probes together first to hear what a good connection sounds like.

## A simple troubleshooting method

When a circuit does not work, do not start replacing parts. Measure instead:

1. Check the supply voltage at the battery or the Arduino 5V pin.
2. Check that the same voltage reaches the breadboard rails.
3. Follow the circuit from the supply, measuring the voltage at each point, until it suddenly drops to zero or changes in a way you did not expect. The fault is between the last good point and the first bad one.

In my experience, most circuits that "do not work" have a wiring fault, not a broken part, and this method finds it within minutes.

{% include guide-more.html %}

</div>

---
layout: archive
title: "How to Plan a Mechatronics Project on a $100 Budget"
permalink: /resources/notes/plan-a-100-dollar-project/
author_profile: true
sitemap: false
description: "How student teams can choose, budget and schedule a mechatronics project that fits five or six weeks and about $100, and build it in stages so it works on demo day."
---

{% include base_path %}
{% include cv-style.html %}
{% include guide-style.html %}

<div class="cv gd" markdown="1">

<a class="gd-back" href="{{ base_path }}/resources/">&larr; Resources</a>
<p class="gd-meta"><span class="gd-tag">Teaching note</span> 7 min read &middot; Dr. Afaque Manzoor</p>

<p class="gd-lead">In my introductory circuits course, student teams design and build their own working mechatronic system in five to six weeks, on a budget of about $100. The teams that finish with a device that works on demo day are rarely the ones with the most ambitious idea. They are the ones that planned the right size of project and built it in stages.</p>

## Step 1: Pass the one-sentence test

Before choosing parts, describe the project in one sentence with **one input, one decision and one output**:

> When a car comes within 10 cm of the gate (input), the controller checks whether a space is free (decision), and a servo lifts the gate (output).

If the idea needs three sentences, it is probably too big for the time. Build the one-sentence version first. Extra features come after the core works.

## Step 2: Write requirements you can test

"The gate should open quickly" cannot be tested. "The gate opens within 1 second when an object is within 10 cm, and closes 3 seconds after it leaves" can. Write three to five requirements like this. They tell the team what to build, and on demo day they show whether it works.

## Step 3: Draw the block diagram

Draw four boxes: **inputs** (sensors, buttons), **controller** (Arduino, ESP32 or Raspberry Pi), **outputs** (motors, servos, LEDs, screens), and **power**. Connect them with arrows. The power box is the one teams forget, and it causes most late-stage failures. Decide early which parts run from the board and which need their own battery.

## Step 4: Build the budget, with spares

A typical budget for a project of this size looks like this:

| Item | Typical cost |
| --- | --- |
| Microcontroller board | often already owned, or about $15 to $30 |
| Sensors | about $2 to $10 each |
| Servo or small motors | about $3 to $15 each |
| Motor driver or transistors | about $1 to $10 |
| Display (LCD, OLED, LED matrix) | about $5 to $15 |
| Batteries and holders | about $5 to $15 |
| Enclosure materials, fasteners, 3D printing filament | about $5 to $20 |
| **Spare parts** | **about 15 to 20% of the total** |

Prices vary, so check current listings. Two rules matter more than the exact numbers:

1. **Buy spares of anything cheap and easy to damage**: sensors, transistors, LEDs, a second servo. A dead part on the night before the demo costs far more than a spare.
2. **Order in the first week.** Shipping delays are a common reason teams fall behind.

## Step 5: Build in stages

The most reliable schedule for five to six weeks looks like this:

1. **Week 1:** choose the idea, write requirements, draw the block diagram, order parts.
2. **Week 2:** test every sensor and actuator **on its own**, with a short test sketch for each.
3. **Week 3:** combine them on the breadboard and write the main program.
4. **Week 4:** build the mechanical design and the enclosure, and move from USB power to the final battery.
5. **Week 5:** test against each requirement, fix problems, and film the demonstration video.
6. **Week 6:** spare time for what went wrong, then the demo and the report.

Design the enclosure early, but do not glue anything shut until the circuit works on the bench. A circuit inside a closed box cannot be measured.

## Step 6: Plan your Plan B

Decide at the start what a simpler version of the project would be, in case something does not work. Good teams adapt instead of giving up. Two examples from recent projects:

- A **sign language glove** team found that two of its five flex sensors were not working reliably. Instead of stopping, they narrowed the goal to four gestures read from the three working fingers, and delivered a glove that recognized them reliably.
- A **music light** project started as a fully analog filter circuit. When testing showed the microphone signal was too small for that design, the project moved to an Arduino version that sorted the sound into frequency bands in code, and it worked.

Both reports explained what changed and why. That honesty is part of engineering, and I value it as much as the final result.

## Step 7: Document as you go

Take photos of every stage, save a short video whenever something works for the first time, and keep each working version of the code (Git, or at least dated copies). The final report and the demonstration video then take a few hours instead of a few days, and if a later change breaks something, the last working version is still there.

## Summary

- One input, one decision, one output, then add features
- Requirements you can test
- A block diagram that includes power
- A budget with spares, ordered in week 1
- Test each part alone before combining
- A simpler Plan B agreed at the start
- Photos, videos and code versions saved along the way

For ideas, see [30 project ideas for a mechatronics course]({{ base_path }}/resources/project-ideas/).

{% include guide-more.html %}

</div>

---
layout: archive
title: "The 10 Most Common Wiring Mistakes in Student Projects"
permalink: /resources/notes/common-wiring-mistakes/
author_profile: true
sitemap: false
description: "Ten wiring mistakes that stop student mechatronics projects from working, from missing common grounds to motors on the Arduino 5V pin, and how to avoid each one."
---

{% include base_path %}
{% include cv-style.html %}
{% include guide-style.html %}

<div class="cv gd" markdown="1">

<a class="gd-back" href="{{ base_path }}/resources/">&larr; Resources</a>
<p class="gd-meta"><span class="gd-tag">Teaching note</span> 8 min read &middot; Dr. Afaque Manzoor</p>

<p class="gd-lead">Every semester, student teams in my circuits course build their own mechatronic systems: robots, games, smart home devices and measurement tools. The ideas are always different. The problems that stop them from working are almost always the same. Here are the ten I see most often, and how to avoid each one.</p>

## 1. No common ground

**What happens:** the motor or sensor works when tested alone, but does nothing when connected to the Arduino.

**Why:** a signal voltage only means something relative to a reference. If the Arduino and the motor battery do not share a ground, a "HIGH" signal from the Arduino has no meaning to the transistor or driver on the other side.

**Fix:** connect the grounds of every power source together: the Arduino GND, the battery minus and the driver ground.

## 2. Motors and servos powered from the Arduino 5V pin

**What happens:** the Arduino resets or freezes every time the motor starts, or the servo shakes.

**Why:** motors draw a large current when they start. The supply voltage dips, and the microcontroller resets.

**Fix:** give motors and servos their own battery or power module, and keep the grounds connected. Teams that do this early save themselves days of confusion. In one recent robot arm project, the team powered both servos from an external battery pack for exactly this reason, and the arm moved smoothly even under load. A password safe team used a separate power module for its servo latch.

## 3. An LED with no resistor, or the wrong one

**What happens:** the LED is very bright for a moment, then dead. Sometimes the Arduino pin is damaged too.

**Fix:** always put a resistor in series with an LED. Calculate it with R = (V supply &minus; V LED) / I, and round up to the next standard value. My [LED resistor guide]({{ base_path }}/resources/led-resistor/) has a calculator.

## 4. Breadboard confusion

**What happens:** a part seems dead, or half of the circuit has no power.

**Why:** a part with both legs in the same group of five holes is shorted out. On long breadboards, the power rails are often split in the middle.

**Fix:** learn which holes are connected (see [how a breadboard works]({{ base_path }}/resources/breadboard/)), and check the rail voltage at both ends of the board.

## 5. Floating inputs

**What happens:** a button seems to press itself. The Arduino reads random HIGHs and LOWs even when nobody touches anything.

**Why:** an input pin that is not connected to anything "floats" and picks up electrical noise.

**Fix:** use `pinMode(pin, INPUT_PULLUP)` and wire the button between the pin and ground. The pin then reads HIGH normally and LOW when pressed.

## 6. Mixing 5 V and 3.3 V parts

**What happens:** a sensor works on an Arduino Uno, but damages or confuses an ESP32 or a newer board.

**Why:** many boards, including the ESP32 family, run at 3.3 V and their pins are not designed for 5 V signals. Many low-cost sensor modules output 5 V.

**Fix:** check the logic voltage of every board and module before wiring. A simple voltage divider can bring a 5 V signal down to 3.3 V. One team building a gumball dispenser did exactly this for its ultrasonic sensor's 5 V echo signal, so it would be safe for their 3.3 V Arduino Nano ESP32.

## 7. No flyback diode on a motor, relay or solenoid

**What happens:** the transistor fails after a few runs, or the Arduino resets when the motor switches off.

**Why:** coils produce a voltage spike when their current is switched off.

**Fix:** put a diode across every motor, relay coil or solenoid that a transistor switches, with its stripe toward the positive supply. Many relay modules already include one. My [motor guide]({{ base_path }}/resources/motors/) shows where it goes.

## 8. A weak power source

**What happens:** everything works on USB power at the desk, then fails on battery during the demo.

**Why:** a 9 V battery cannot deliver much current, and its voltage drops quickly under a motor load. A device that drew its power from the laptop during testing suddenly has much less available.

**Fix:** test on the final power source early. Use AA packs, rechargeable battery packs or a proper power supply for anything with motors, and measure the battery voltage while the motor runs.

## 9. Designing around a signal nobody measured

**What happens:** the circuit is built correctly, but it does not respond.

**Why:** the team assumed what the sensor would output instead of measuring it.

**Fix:** measure the real signal first, with a multimeter, the Serial Plotter or an oscilloscope, and then design the rest of the circuit around it. In one music light project, the student built a careful analog filter circuit, and the filters worked perfectly when tested with a function generator. But the microphone's real output was only a few millivolts, far too small to drive the rest of the circuit. Rebuilding the idea around an Arduino solved it, and the project report explains the whole journey honestly. The same project ran into a second problem worth knowing: the LEDs disturbed the microphone readings, which was fixed by switching the LEDs off for a moment during each reading.

## 10. Rewiring with the power on

**What happens:** a spark, a hot part, or a board that never works again.

**Why:** while moving wires, it is easy to touch 5 V or the battery to ground, or to a pin, for a moment. That brief short circuit can be enough to damage a board.

**Fix:** unplug the power before changing any wire. Check the new wiring once more, then power up. It takes ten seconds and saves boards.

## The habit behind all ten

Almost every item on this list is caught by the same habit: **build and test one part at a time, and measure instead of guessing.** Teams that check each sensor, each actuator and each power connection on its own before combining them spend their last week improving their project, not searching for a loose wire.

{% include guide-more.html %}

</div>

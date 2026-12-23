---
layout: archive
title: "Powering Motors Safely from an Arduino"
permalink: /resources/motors/
author_profile: true
sitemap: false
description: "Why an Arduino pin cannot drive a motor, how to switch a DC motor with an NPN transistor such as the TIP120, and where the flyback diode and common ground go. With a wiring diagram."
---

{% include base_path %}
{% include cv-style.html %}
{% include guide-style.html %}

<div class="cv gd" markdown="1">

<a class="gd-back" href="{{ base_path }}/resources/">&larr; Resources</a>
<p class="gd-meta"><span class="gd-tag">Motors and power</span> 8 min read &middot; Dr. Afaque Manzoor</p>

<p class="gd-lead">Motors are where mechanical engineering students feel at home, and also where most student circuits fail. The Arduino resets, the motor barely turns, or a transistor gets hot and dies. Almost every one of these problems comes from three rules: keep motor current away from the Arduino pin, give the motor its own power, and protect the circuit from the motor's voltage spike.</p>

## Why a pin cannot drive a motor

An Arduino Uno pin should supply no more than about 20 mA in normal use, and 40 mA is its absolute maximum. A small hobby DC motor typically draws a few hundred milliamps while running, and several times more for a moment when it starts or when it is stalled.

So the Arduino pin can only send a **signal**. A transistor, controlled by that signal, switches the much larger motor current, and a separate battery supplies it.

| What | Typical current |
| --- | --- |
| Arduino Uno pin, recommended | up to about 20 mA |
| One LED | 5 to 20 mA |
| Small hobby DC motor, running | about 100 to 500 mA |
| The same motor, starting or stalled | several times its running current |

Check the datasheet of your motor for its stall current. Choose the transistor and the battery for the stall current, not the running current.

## The basic circuit: an NPN transistor switch

<figure>
<img src="{{ base_path }}/images/resources/motor.svg" alt="Wiring diagram: Arduino pin 9 through a 1 kilo-ohm resistor to the base of an NPN transistor, a 10 kilo-ohm pull-down from base to ground, the motor between the battery positive and the collector, a flyback diode across the motor with its stripe toward positive, and the emitter, Arduino ground and battery minus connected together">
<figcaption>A low-side NPN transistor switch for one DC motor, with speed control from a PWM pin.</figcaption>
</figure>

1. **The motor** connects between the positive terminal of the motor battery and the **collector** of the transistor.
2. **The emitter** connects to ground.
3. **The base** connects to an Arduino PWM pin (marked ~) through a resistor of about 1 k&Omega;. This resistor limits the base current, which protects both the Arduino pin and the transistor.
4. **A 10 k&Omega; pull-down resistor** from the base to ground keeps the motor off while the Arduino is starting up or being programmed, when the pin is not yet driven.
5. **The flyback diode** goes across the motor, with its stripe (cathode) toward the battery positive.
6. **All grounds connect together:** Arduino GND, the transistor emitter and the battery minus.

With this circuit, `digitalWrite(9, HIGH)` turns the motor on, and `analogWrite(9, value)` with a value from 0 to 255 controls its speed.

### Choosing the transistor

The **TIP120** is a good choice for most small DC motors and is easy to find in kits. It is a Darlington transistor, two NPN transistors in one package, so a very small base current switches a large motor current. With a 1 k&Omega; base resistor, the Arduino pin supplies only about 3 to 4 mA, and the TIP120 can switch up to a few amperes. It does lose roughly 1 to 2 V across itself at motor currents, so the motor gets slightly less than the battery voltage, and the transistor gets warm. Above about 1 A, add a small heat sink.

For very small motors, up to about 300 mA, a **PN2222** or **2N2222** also works, with a base resistor of about 270 &Omega;. Check the pin order on the datasheet: it is different for the TIP120 and the PN2222.

For larger motors, or when the voltage loss matters, a logic-level N-channel MOSFET such as the IRLZ44N is a more efficient switch, wired in the same low-side position.

## The flyback diode

A motor is a coil of wire. When the transistor switches the current off, the coil tries to keep the current flowing and produces a sudden voltage spike, which can be much larger than the battery voltage. That spike can destroy the transistor or reset the Arduino.

The diode gives that current a safe path back through the motor until it dies away. A 1N4001 works for small motors; a Schottky diode such as the 1N5819 reacts faster and is a better choice. **The stripe must face the positive supply.** Placed the wrong way, the diode shorts the battery as soon as the motor turns on.

## Separate power, common ground

- **Power the motor from its own battery**, for example a pack of 4 AA cells for a small 6 V motor. Do not power motors from the Arduino 5V pin or from the USB port. The sudden current draw makes the voltage dip and the Arduino resets.
- **Connect the grounds together.** The base current flows back to the Arduino through ground. If the Arduino ground and the battery ground are not connected, the transistor never switches on and the motor never turns.
- **Avoid 9 V batteries for motors.** They cannot deliver much current and run down quickly.
- **Add a 0.1 &micro;F ceramic capacitor** across the motor terminals if the motor makes your sensors or serial readings noisy. Brushed motors create electrical noise.

<div class="gd-box gd-mistake" markdown="1">
**Common mistake: the Arduino resets every time the motor starts.** This is almost always a power problem: the motor shares the Arduino's supply, the flyback diode is missing, or the grounds are connected through a long, thin wire. Give the motor its own battery, add the diode, and keep the ground wires short.
</div>

## When you need more than on and off

- **Forward and reverse:** use an H-bridge motor driver, which switches the direction of the current. Modules based on the TB6612FNG or the DRV8833 are efficient choices for small motors. The older L298N is common and robust, but it loses about 2 V or more inside the chip, so the motor gets less voltage.
- **Servos:** they have their own driver inside and take a signal directly from a pin. Still, power anything more than one small, lightly loaded servo from a separate 5 to 6 V supply, and connect the grounds.
- **Stepper motors:** use a stepper driver module matched to the motor's current.

## Checklist before you power up

- Motor on its own battery, not the Arduino 5V pin or USB
- NPN transistor (TIP120 or PN2222) with its pins checked on the datasheet
- Base resistor and pull-down resistor in place
- Flyback diode across the motor, stripe toward positive
- All grounds connected together
- Transistor, battery and wires sized for the stall current

{% include guide-more.html %}

</div>

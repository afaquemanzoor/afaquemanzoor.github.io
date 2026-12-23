---
layout: archive
title: "30 Project Ideas for a Mechatronics Course"
permalink: /resources/project-ideas/
author_profile: true
sitemap: false
description: "Thirty mechatronics project ideas for students, sorted by difficulty, with the main sensors and actuators for each. All were built by student teams in an introductory circuits course."
---

{% include base_path %}
{% include cv-style.html %}
{% include guide-style.html %}

<div class="cv gd" markdown="1">

<a class="gd-back" href="{{ base_path }}/resources/">&larr; Resources</a>
<p class="gd-meta"><span class="gd-tag">Projects</span> 9 min read &middot; Dr. Afaque Manzoor</p>

<p class="gd-lead">Every idea on this page was built by a student team in my introductory circuits course for mechanical engineers, usually in five or six weeks and on a budget of about $100. Each project name links to the semester showcase, where you can see the finished device and often a short video.</p>

## How to use this list

- **Starter projects** use one main sensor and one main output. They are a good choice for a first project, or for a team that wants to finish early and polish.
- **Intermediate projects** combine several sensors and actuators, or need careful mechanical design.
- **Advanced projects** involve more physics, math, or system design, and need a team that plans carefully and tests early.

Every project here can be made easier or harder. A parking lot with one space is a starter project; with four spaces, a gate and a screen it becomes an intermediate one.

## Starter projects

| Project | What it does | Main parts |
| --- | --- | --- |
| [Clap-activated lamp]({{ base_path }}/teaching/student-projects/fall-2025/) | A light that turns on and off with a clap, ignoring normal background noise. | Microphone module, LED |
| [Door lock reminder]({{ base_path }}/teaching/student-projects/fall-2026/) | Beeps if the front door stays unlocked for 20 seconds, with a snooze button. | Time-of-flight sensor, buzzer, push button |
| [Light-up memory game]({{ base_path }}/teaching/student-projects/fall-2025/) | The board flashes a pattern of lights and the player repeats it, one step longer each round. | Push buttons, LEDs, buzzer |
| [Automatic light switch]({{ base_path }}/teaching/student-projects/) | Flips a wall switch off with a servo when a room has been empty for a while. | Motion sensor, microphone, servo |
| [Touchless sanitizer dispenser]({{ base_path }}/teaching/student-projects/fall-2024/) | A pump dispenses sanitizer when an ultrasonic sensor sees a hand. | Ultrasonic sensor, small pump, transistor |
| [Automatic fish feeder]({{ base_path }}/teaching/student-projects/fall-2024/) | A motor turns a small cup on top of an aquarium to drop food while no one is home. | Motor, food cup, aquarium mount |
| [Mini parking lot]({{ base_path }}/teaching/student-projects/fall-2026/) | Each space shows green or red, and a screen counts the open spots. | Ultrasonic sensors, LEDs, OLED screen |
| [Color changing lamp]({{ base_path }}/teaching/student-projects/fall-2026/) | A lamp that changes color with the time of day, with brightness buttons. | Real-time clock, RGB LEDs, buttons |
| [Audio visualizer]({{ base_path }}/teaching/student-projects/fall-2026/) | Turns sound in the room into moving waves on an LED matrix. | Microphone module, LED matrix |
| [Countdown timer with a bell]({{ base_path }}/teaching/student-projects/fall-2025/) | A keypad sets the time; at zero, lights flash and a motor strikes a bell. | Keypad, LCD, transistor, DC motor |

## Intermediate projects

| Project | What it does | Main parts |
| --- | --- | --- |
| [Arduino radar]({{ base_path }}/teaching/student-projects/fall-2025/) | An ultrasonic sensor on a servo sweeps 180 degrees and plots nearby objects on a radar screen. | Ultrasonic sensor, servo, computer display |
| [Automatic parking garage]({{ base_path }}/teaching/student-projects/fall-2026/) | A gate opens only when a space is free, and an LCD shows the open spots. | Ultrasonic sensors, servo, LCD |
| [Two axis robot arm]({{ base_path }}/teaching/student-projects/fall-2026/) | Two potentiometers control two servo joints that lift a light object. | Servos, potentiometers, separate battery |
| [Automatic plant watering]({{ base_path }}/teaching/student-projects/fall-2026/) | A pump waters a plant when the soil moisture sensor reads dry. | Soil moisture sensor, pump, converter chip |
| [Wearable posture monitor]({{ base_path }}/teaching/student-projects/fall-2026/) | Vibrates when the wearer slouches forward for more than a few seconds. | IMU (MPU-6050), vibration motor, transistor |
| [Gumball dispenser]({{ base_path }}/teaching/student-projects/fall-2026/) | Two gates release exactly one gumball when a hand comes close, with music. | Ultrasonic sensor, two motors, speaker |
| [Electronic piano keyboard]({{ base_path }}/teaching/student-projects/) | A 13-key keyboard read as a matrix, so many keys need only a few pins. | Limit switches, key matrix, buzzers |
| [Password safe]({{ base_path }}/teaching/student-projects/) | A safe that opens a servo latch only after the right button sequence. | Buttons, servo latch, LEDs, buzzer |
| [Basketball shot tracker]({{ base_path }}/teaching/student-projects/) | Counts made shots with a sensor at the rim and runs a 60 second game. | Ultrasonic sensor, LCD, push button |
| [Line following robot]({{ base_path }}/teaching/student-projects/fall-2024/) | A two-wheel robot steers to follow a black tape line on the floor. | Infrared line sensors, motor driver, DC motors |
| [Sun-seeking plant robot]({{ base_path }}/teaching/student-projects/fall-2025/) | Drives a plant to several spots, measures the light, and returns to the brightest. | Light sensor, DC motors, motor driver |
| [Sign language glove]({{ base_path }}/teaching/student-projects/fall-2026/) | Flex sensors on the fingers recognize hand gestures and show a number on a screen. | Flex sensors, voltage dividers, LCD |

## Advanced projects

| Project | What it does | Main parts |
| --- | --- | --- |
| [Smart wing with automatic aileron]({{ base_path }}/teaching/student-projects/fall-2026/) | A pressure sensor measures airspeed and a servo sets the aileron angle to match. | Pressure sensor, servo, CAD airfoil |
| [Punch strength tester]({{ base_path }}/teaching/student-projects/fall-2026/) | A spring-loaded target and an accelerometer turn a punch into a force score. | Accelerometer, linear rails, spring, 7-segment display |
| [Automatic pet feeder]({{ base_path }}/teaching/student-projects/fall-2026/) | Feeds a pet twice a day and weighs the food so the bowl is never overfilled. | Load cell, servo, real-time clock |
| [Star and location pointer]({{ base_path }}/teaching/student-projects/fall-2025/) | Two stepper motors point an arrow at a chosen star or a faraway city. | Stepper motors, real-time clock, astronomy math |
| [Maze-solving robot]({{ base_path }}/teaching/student-projects/fall-2024/) | Finds its way through a maze using distance sensors and the right-hand rule. | Ultrasonic sensors, DC motors, motor driver |
| [Digital logic combination lock]({{ base_path }}/teaching/student-projects/fall-2026/) | Opens a 12 V deadbolt for the correct code using only logic chips, with no microcontroller. | Logic gates, 555 timer, MOSFET, solenoid |
| [Solar-powered phone charger]({{ base_path }}/teaching/student-projects/fall-2025/) | Stores solar energy in a battery and charges a phone, while showing current and voltage. | Solar panels, LiPo battery, boost converter, current sensor |
| [LED piano trainer]({{ base_path }}/teaching/student-projects/fall-2026/) | An LED strip above a keyboard lights the next key to play. | Raspberry Pi, addressable LED strip, USB MIDI |

## Choosing an idea

<div class="gd-box" markdown="1">
**A good test:** can you describe the project in one sentence with one input, one decision and one output? For example: *"When the soil is dry (input), the controller (decision) turns on a pump (output)."* If you need three sentences, the project may be too big for the time you have. Build the one-sentence version first, then add features.
</div>

Projects that solve a problem the team really has tend to turn out best. Students built the door lock reminder because they kept forgetting to lock their own apartment, and the automatic light switch to stop a team room's lights being left on overnight. A real user gives the team clear requirements and a way to test whether the device works.

For planning your project, see my teaching note on [how to plan a mechatronics project on a $100 budget]({{ base_path }}/resources/notes/plan-a-100-dollar-project/).

{% include guide-more.html %}

</div>

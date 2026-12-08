---
title: "Reviewer at the Fall 2026 MEMS Design Expo"
date: 2026-12-08
categories: [talks]
image: /images/talks/design-expo-2026-reviewer-badge.jpg
excerpt: "I served as Reviewer 8 at the Fall 2026 MEMS Design Expo, reviewing six senior design teams in MEMS 4110 across two sessions, from soccer robots to a cyclic stretching device."
---

{% include base_path %}

<style>
.ex-vids { display: grid; grid-template-columns: repeat(auto-fit, minmax(220px, 1fr)); gap: 14px; margin: 16px 0 24px; }
.ex-vids figure { margin: 0; }
.ex-vids video { width: 100%; height: 300px; object-fit: cover; border-radius: 10px; background: #111; display: block; }
.ex-vids figcaption { font-size: 0.85rem; color: #666; margin-top: 6px; line-height: 1.4; }
</style>


Today I served as a faculty reviewer, Reviewer 8, at the **Fall 2026 MEMS Design Expo** at Washington University in St. Louis. The expo is the final event of **MEMS 4110: Mechanical Engineering Design Project**, the senior capstone design course in our department, taught by Prof. Okamoto and Prof. Bersi.

This year the course had thirty-five design teams working on twenty-five projects sponsored by external and faculty customers. Each team of three or four students worked through the full design process over the semester: interviewing their customer, studying existing products, standards and patents, comparing design concepts, and building and testing prototypes. At the expo, each team presented its final prototype to faculty and alumni reviewers, project customers, classmates and guests.

I reviewed two sessions, with three teams in each session.

**Session 1 (9:30 to 10:30 am)**

- **C2: Soccer Robot Challenge.** A compact round robot for a soccer challenge. It rides on three omnidirectional wheels so it can move in any direction, and an ESP32 microcontroller runs the motors from an onboard battery.
- **G1: System to Make Soft Round Spheres to be Used as Stress Probes.** A bench-top system that forms very small soft spheres, which researchers can use as probes to measure stress. The prototype uses two 3D printed discs on a wooden frame, one of them turned by a small DC motor.
- **A1: Robotic Weed Control, Drive System.** The drive system for a field robot that removes weeds. The team built the chassis from aluminum extrusion, with large outdoor wheels driven by DC gear motors and powered by a 12 V battery.

{% include photo-gallery.html id="designexpo2026s1" photos=site.data.galleries.designexpo2026s1 %}

**Session 2 (10:30 to 11:30 am)**

- **J1: System for Applying Controllable Cyclic Axial Stretch.** A bench-top device that stretches a soft sample back and forth in a controlled, repeating cycle. A stepper motor drives a lead screw stage that pulls the sample, which is held by a clamp inside a small bath, and a digital dial indicator reads the displacement.
- **K2: Game Tile Assistant.** A device that helps players move game tiles. The team built an XY gantry from aluminum extrusion, with stepper motors that move a carriage over the playing surface, operated with a small handheld controller.
- **K1: Robotic Weed Control, Drive System.** A second team working on the same project as A1. While the A1 team used large wheels, this team chose tracks, like a small tank, built on a slotted metal frame with 3D printed track guides. The two teams took different approaches to the same design problem.

{% include photo-gallery.html id="designexpo2026s2" photos=site.data.galleries.designexpo2026s2 %}

<div class="ex-vids">
<figure><video controls muted loop playsinline preload="metadata" poster="{{ base_path }}/videos/expo2026/k2-game-tile-assistant.jpg"><source src="{{ base_path }}/videos/expo2026/k2-game-tile-assistant.mp4" type="video/mp4"></video><figcaption>K2: The XY gantry of the Game Tile Assistant</figcaption></figure>
</div>

**Also at the expo**

Between my review sessions, I also visited a few other teams:

- **S1: Soccer Robot Challenge.** The second soccer robot team, with a wheeled robot in a 3D printed body, shown here driving in the soccer arena.
- **C1: Anti-Slosh Water Payload for the SAE Aero Design Competition.** A 3D printed water tank for a competition aircraft, with internal baffle rings that keep the water from sloshing in flight.
- **A2: Seat Lift for Hunting Chair.** A motorized scissor lift, driven by a lead screw, that raises the seat of a hunting chair.
- **B2: Design and Fabrication of a Compliant Cardiac Flow Phantom.** A soft model of the heart connected to tubing, used to study flow.

{% include photo-gallery.html id="designexpo2026other" photos=site.data.galleries.designexpo2026other %}

<div class="ex-vids">
<figure><video controls muted loop playsinline preload="metadata" poster="{{ base_path }}/videos/expo2026/s1-soccer-robot.jpg"><source src="{{ base_path }}/videos/expo2026/s1-soccer-robot.mp4" type="video/mp4"></video><figcaption>S1: The soccer robot driving in the arena</figcaption></figure>
<figure><video controls muted loop playsinline preload="metadata" poster="{{ base_path }}/videos/expo2026/b2-cardiac-phantom.jpg"><source src="{{ base_path }}/videos/expo2026/b2-cardiac-phantom.mp4" type="video/mp4"></video><figcaption>B2: The compliant cardiac flow phantom</figcaption></figure>
</div>

{% include photo-gallery.html id="designexpo2026" photos=site.data.galleries.designexpo2026 %}

It was a pleasure to see how much the students built in one semester and how clearly they explained their design decisions. Congratulations to all the teams, and thank you to the course instructors, course assistants and project customers for a well-organized event.

---
layout: archive
title: "Choosing a Resistor for an LED"
permalink: /resources/led-resistor/
author_profile: true
sitemap: false
description: "How to calculate the current-limiting resistor for an LED, with typical LED forward voltages and a calculator that picks the next standard resistor value."
---

{% include base_path %}
{% include cv-style.html %}
{% include guide-style.html %}

<style>
  .gd-calc { border: 1px solid var(--cv-line); border-radius: 14px; padding: 18px; margin: 20px 0; }
  .gd-calc-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(170px, 1fr)); gap: 12px; }
  .gd-calc label { display: block; font-size: 0.8rem; font-weight: 700; color: var(--cv-muted); margin-bottom: 4px; }
  .gd-calc input, .gd-calc select { width: 100%; padding: 8px 10px; border: 1px solid var(--cv-line); border-radius: 8px; font: inherit; font-size: 0.95rem; background: var(--global-bg-color, #fff); color: inherit; box-sizing: border-box; }
  .gd-calc-out { display: grid; grid-template-columns: repeat(auto-fit, minmax(150px, 1fr)); gap: 10px; margin-top: 16px; }
  .gd-calc-out div { background: var(--cv-soft); border-radius: 10px; padding: 10px 12px; }
  .gd-calc-out b { display: block; font-size: 1.35rem; color: var(--cv-accent); }
  .gd-calc-out span { font-size: 0.78rem; color: var(--cv-muted); }
  .gd-calc-warn { margin: 12px 0 0; font-size: 0.88rem; color: #c0392b; min-height: 1em; }
</style>

<div class="cv gd" markdown="1">

<a class="gd-back" href="{{ base_path }}/resources/">&larr; Resources</a>
<p class="gd-meta"><span class="gd-tag">Circuit basics</span> 5 min read &middot; Dr. Afaque Manzoor</p>

<p class="gd-lead">An LED connected straight to a battery or an Arduino pin can burn out in a moment, or damage the pin. A single resistor in series fixes this by limiting the current. Choosing it takes one formula.</p>

## Why an LED needs a resistor

An LED does not behave like a light bulb. Once the voltage across it reaches its **forward voltage**, small increases in voltage cause very large increases in current. Without something to limit the current, it rises until the LED or the pin driving it is damaged. A resistor in series sets the current to a safe value.

## The formula

The resistor takes whatever voltage the LED does not:

<p class="gd-formula">R = (V<sub>supply</sub> &minus; V<sub>LED</sub>) / I<sub>LED</sub></p>

- **V supply** is your source: 5 V from an Arduino Uno pin, 3.3 V from an ESP32, or the battery voltage.
- **V LED** is the forward voltage of the LED, from its datasheet or the table below.
- **I LED** is the current you want, in amperes. 10 mA (0.010 A) is plenty for an indicator LED.

**Example:** a red LED (about 2.0 V) on a 5 V Arduino pin, at 10 mA:

R = (5 &minus; 2.0) / 0.010 = 300 &Omega;. The next standard value up is **330 &Omega;**, which gives about 9 mA.

Always round **up** to the next standard value. A slightly larger resistor gives slightly less current, which is safe. A smaller one gives more.

## Typical forward voltages

| LED color | Typical forward voltage |
| --- | --- |
| Red | 1.8 to 2.2 V |
| Yellow and orange | 2.0 to 2.2 V |
| Green (standard) | 2.0 to 2.2 V |
| Bright green, blue, white | 3.0 to 3.4 V |

These are typical values for common 5 mm and 3 mm LEDs. Your LED's datasheet gives the exact value and its maximum current, which is often 20 mA for these small LEDs.

## Calculator

</div>

<div class="cv gd gd-calc" id="led-calc">
  <div class="gd-calc-grid">
    <div><label for="lc-vs">Supply voltage (V)</label><input id="lc-vs" type="number" step="0.1" min="0" value="5"></div>
    <div><label for="lc-color">LED color</label>
      <select id="lc-color">
        <option value="2.0">Red (about 2.0 V)</option>
        <option value="2.1">Yellow or orange (about 2.1 V)</option>
        <option value="2.1">Standard green (about 2.1 V)</option>
        <option value="3.2">Bright green, blue or white (about 3.2 V)</option>
        <option value="custom">Other: type the voltage</option>
      </select></div>
    <div><label for="lc-vf">LED forward voltage (V)</label><input id="lc-vf" type="number" step="0.1" min="0" value="2.0"></div>
    <div><label for="lc-i">LED current (mA)</label><input id="lc-i" type="number" step="1" min="1" value="10"></div>
  </div>
  <div class="gd-calc-out">
    <div><b id="lc-r">300 &Omega;</b><span>Calculated resistance</span></div>
    <div><b id="lc-std">330 &Omega;</b><span>Standard resistor to use</span></div>
    <div><b id="lc-ia">9.1 mA</b><span>Actual current with it</span></div>
    <div><b id="lc-p">0.03 W</b><span>Power in the resistor</span></div>
  </div>
  <p class="gd-calc-warn" id="lc-warn"></p>
</div>

<div class="cv gd" markdown="1">

The standard values come from the common E12 series (10, 12, 15, 18, 22, 27, 33, 39, 47, 56, 68, 82, then the same numbers times 10, 100 and so on), which is what most resistor kits contain.

## Driving LEDs from an Arduino pin

An Arduino Uno pin should supply no more than about 20 mA in normal use. The ATmega328P chip on the Uno has an absolute maximum of 40 mA per pin, and that is a damage limit, not a target. The whole chip also has a total current limit, so ten LEDs at 20 mA each is already too much.

For indicator LEDs, 5 to 10 mA is usually bright enough. If you need many LEDs, or high brightness, let a transistor or a driver chip switch them, and let the Arduino only send the signal.

<div class="gd-box gd-mistake" markdown="1">
**Common mistake: one resistor shared by several LEDs in parallel.** LEDs of the same color still have slightly different forward voltages, so the one with the lowest voltage takes most of the current and the others stay dim. Give each LED its own resistor.
</div>

<div class="gd-box" markdown="1">
**Which way round?** The longer leg of an LED is the anode (+), and the flat edge on the rim marks the cathode (&minus;). The resistor can go on either side of the LED; it limits the current the same way.
</div>

## Check the power rating too

The resistor turns the extra voltage into heat. Its power is P = I&sup2; &times; R. In the example above, (0.009 A)&sup2; &times; 330 &Omega; is about 0.03 W, far below the 0.25 W rating of a common breadboard resistor. Power only becomes a concern with high-current LEDs or high supply voltages, such as 12 V LED strips.

{% include guide-more.html %}

</div>

<script>
  (function () {
    /* E12 standard values for one decade */
    var E12 = [1.0, 1.2, 1.5, 1.8, 2.2, 2.7, 3.3, 3.9, 4.7, 5.6, 6.8, 8.2];
    var vs = document.getElementById("lc-vs"), vf = document.getElementById("lc-vf"), cur = document.getElementById("lc-i"), col = document.getElementById("lc-color");
    function nextStd(r) {
      var d = Math.pow(10, Math.floor(Math.log10(r)));
      for (var k = 0; k < 3; k++) {
        for (var i = 0; i < E12.length; i++) { var v = E12[i] * d; if (v >= r * 0.999) return Math.round(v * 100) / 100; }
        d = d * 10;
      }
      return r;
    }
    function fmtR(r) { if (r >= 1000) return (Math.round(r / 10) / 100) + " k\u03A9"; return (Math.round(r * 10) / 10) + " \u03A9"; }
    function calc() {
      var V = parseFloat(vs.value), F = parseFloat(vf.value), I = parseFloat(cur.value) / 1000, w = "";
      var out = ["lc-r", "lc-std", "lc-ia", "lc-p"].map(function (id) { return document.getElementById(id); });
      if (!(V > 0) || !(F >= 0) || !(I > 0)) { out.forEach(function (o) { o.textContent = "\u2013"; }); document.getElementById("lc-warn").textContent = "Enter a supply voltage, a forward voltage and a current."; return; }
      if (V <= F) { out.forEach(function (o) { o.textContent = "\u2013"; }); document.getElementById("lc-warn").textContent = "The supply voltage must be higher than the LED forward voltage, or the LED will not light."; return; }
      var R = (V - F) / I, S = nextStd(R), Ia = (V - F) / S, P = Ia * Ia * S;
      out[0].textContent = fmtR(R); out[1].textContent = fmtR(S);
      out[2].textContent = (Math.round(Ia * 10000) / 10) + " mA"; out[3].textContent = (P < 0.01 ? "< 0.01" : (Math.round(P * 100) / 100)) + " W";
      if (I > 0.02) w = "Most small LEDs are rated for about 20 mA at most, and an Arduino pin should stay below about 20 mA. Check the datasheet.";
      else if (P > 0.2) w = "This is close to the 0.25 W rating of a common resistor. Use a 0.5 W resistor.";
      document.getElementById("lc-warn").textContent = w;
    }
    col.addEventListener("change", function () { if (col.value !== "custom") vf.value = col.value; calc(); });
    vf.addEventListener("input", function () { col.value = "custom"; calc(); });
    [vs, cur].forEach(function (el) { el.addEventListener("input", calc); });
    calc();
  })();
</script>

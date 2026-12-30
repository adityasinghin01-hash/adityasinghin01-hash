<div align="center">

### `aditya@github ~ $ whoami`

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./card-dark.svg">
  <img src="./card-light.svg" alt="ASCII portrait and profile info" width="880">
</picture>

<br><br>

### `aditya@github ~ $ ls ./work`

</div>

<table>
<tr>
<td width="50%" valign="top">
<a href="https://offproof.vercel.app"><img src="./work/offproof.webp" alt="Offproof: the lights of eight logins go off one after another" width="100%"></a>
<br><b><code>offproof/</code></b><br>
Someone leaves a job, their logins stay open. This Jira app switches each one off, then goes back to check.<br>
<a href="https://offproof.vercel.app">site</a> · <a href="https://youtu.be/e0ET0U61uh0">demo 4:38</a>
</td>
<td width="50%" valign="top">
<a href="https://fuelprint-demo.vercel.app"><img src="./work/fuelprint.webp" alt="FuelPrint: a 3D factory at night, its white steam turns to brown coal smoke" width="100%"></a>
<br><b><code>fuelprint/</code></b><br>
Whose smoke is that? It follows night smoke back to the factory and seals the evidence. Built with a team.<br>
<a href="https://fuelprint-demo.vercel.app">walk one night</a> · <a href="https://github.com/adityasinghin01-hash/fuelprint-innotech">code</a>
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="https://sentinelward-inside.vercel.app"><img src="./work/sentinelward.webp" alt="SentinelWard: a hospital ward screen, zooming in on a hacked monitor" width="100%"></a>
<br><b><code>sentinelward/</code></b><br>
The ICU alarm is ringing. Is it the patient, a broken sensor, or someone faking the monitor? Team of five, IBM Z Datathon.<br>
<a href="https://sentinelward-inside.vercel.app">how it works</a> · <a href="https://github.com/adityasinghin01-hash/sentinelward">code</a>
</td>
<td width="50%" valign="top">
<img src="./work/dawacheck.webp" alt="DawaCheck: a medicine strip is scanned, a squirrel detective says do not use" width="100%">
<br><b><code>dawacheck/</code></b><br>
Scan a medicine strip. Parkhi, a squirrel detective, tells you in Hindi if that batch failed a government lab test. Built with a team.<br>
private for now
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="https://goldgraft.vercel.app"><img src="./work/goldgraft.webp" alt="GoldGraft: old PayPal code is found, rewritten and tested, line by line" width="100%"></a>
<br><b><code>goldgraft/</code></b><br>
Same old shop, new checkout. It finds the old PayPal code, writes the new one, and tests the payments first. Built with a team.<br>
<a href="https://goldgraft.vercel.app">demo</a> · <a href="https://github.com/adityasinghin01-hash/GoldGraft">code</a>
</td>
<td width="50%" valign="top">
<a href="https://github.com/adityasinghin01-hash/tote"><img src="./work/tote.webp" alt="tote: a terminal opens a box and scores 4 out of 4 on the quiz" width="100%"></a>
<br><b><code>tote/</code></b><br>
Your AI assistant’s memory, moved to a new computer with one command. Then it asks questions to prove nothing fell out.<br>
<a href="https://github.com/adityasinghin01-hash/tote">code</a>
</td>
</tr>
</table>

<div align="center">

<br>

### `aditya@github ~ $ ./contributions.sh`

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./heatmap-dark.svg">
  <img src="./heatmap-light.svg" alt="Contribution graph" width="880">
</picture>

<br>

<a href="https://github.com/adityasinghin01-hash">GitHub</a> &nbsp;·&nbsp;
<a href="https://x.com/aditya_s0z">X</a> &nbsp;·&nbsp;
<a href="https://www.linkedin.com/in/aditya-singh-aa365a386">LinkedIn</a>

</div>

<!--
  Everything above is generated. Do not hand-edit the SVGs.

    python3 scripts/fetch_contributions.py   # data/contributions.json
    python3 scripts/render_heatmap_svg.py    # heatmap-{dark,light}.svg
    python3 scripts/make_card_svg.py         # card-{dark,light}.svg

  Copy lives in scripts/profile.py, palette in scripts/theme.py.

  theme.py deliberately has no third-party imports. The scheduled workflow
  installs nothing and runs only the heatmap, so anything it imports must be
  stdlib — pulling shared constants out of the portrait module (which needs
  Pillow) failed every run with ModuleNotFoundError.

  The portrait is kept as letters in data/portrait.txt. The photo itself is not
  in this repo, on purpose. The moving thumbnails in work/ come from
  scripts/make_loops.py (recordings of the real products).

  To preview an animation locally — static converters render these blank,
  because elements start hidden and only SMIL brings them in:

    ./scripts/preview.sh card-dark.svg /tmp/out.png 11000
-->

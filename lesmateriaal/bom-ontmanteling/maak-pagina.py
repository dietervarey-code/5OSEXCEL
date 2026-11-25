# -*- coding: utf-8 -*-
"""Bouwt bom.html: de ontmantelingsconsole.

De code staat NIET in de pagina. Wat er wel in staat is het kengetal uit
antwoorden.py. Dat houdt tegen dat iemand met Ctrl+U de code uit de
broncode plukt; echte beveiliging is het niet, en dat hoeft ook niet.

Alles zit in één bestand: geen afbeeldingen, geen geluidsbestanden, geen
bibliotheken. De muziek wordt in de browser zelf gemaakt met de Web Audio
API, zodat de pagina het ook doet zonder internet — van een USB-stick, in
een lokaal zonder wifi.
"""
import importlib.util
import os
import sys

sys.dont_write_bytecode = True

HIER = os.path.dirname(os.path.abspath(__file__))


def laad(naam, bestand):
    s = importlib.util.spec_from_file_location(naam, os.path.join(HIER, bestand))
    m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m


g = laad('g', 'gegevens.py')
a = laad('a', 'antwoorden.py')

UIT = os.path.join(HIER, g.PAGINA)

SJABLOON = r'''<meta charset="utf-8">
<title>__PAGINATITEL__</title>
<meta name="claude:viewport-fit-sides" content="cover">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Oswald:wght@400;600&family=IBM+Plex+Mono:wght@400;600&display=swap">
<style>
/* Lay-out: één console, gecentreerd, die op een beamer van achteraan de
   klas leesbaar is. Bewust één donkere wereld — dit is geen document. */
:root{
  --bg:#0c0d0e; --paneel:#16181a; --lijn:#2b2f33; --fg:#e9e5de; --dim:#8b918f;
  --amber:#f0a500; --rood:#d7263d; --groen:#36b56a;
  --display:"Oswald","Haettenschweiler","Arial Narrow",sans-serif;
  --mono:"IBM Plex Mono",ui-monospace,"SFMono-Regular","Consolas",monospace;
  color-scheme:dark;
}
*{box-sizing:border-box}
html,body{height:100%}
body{
  margin:0; background:var(--bg); color:var(--fg); font-family:var(--mono);
  display:flex; align-items:center; justify-content:center;
  padding-left:max(16px,env(safe-area-inset-left,0px));
  padding-right:max(16px,env(safe-area-inset-right,0px));
  padding-block:clamp(12px,3vh,32px);
  overflow:hidden;
}
#schud{width:100%; max-width:760px}
.console{
  background:var(--paneel); border:1px solid var(--lijn); border-radius:6px;
  overflow:hidden; box-shadow:0 24px 60px rgba(0,0,0,.6);
}
.band{
  display:flex; align-items:center; justify-content:space-between; gap:12px;
  flex-wrap:wrap;
  padding:10px 16px; background:#101214; border-bottom:1px solid var(--lijn);
}
.merk{font-family:var(--display); letter-spacing:.14em; text-transform:uppercase;
  font-size:clamp(13px,2.4vw,16px); color:var(--amber)}
.merk span{color:var(--dim)}
.chip{
  font-size:11px; letter-spacing:.18em; text-transform:uppercase;
  border:1px solid var(--lijn); border-radius:999px; padding:4px 10px;
  color:var(--dim);
}
.chip.leeft{border-color:var(--rood); color:var(--rood)}
.chip.klaar{border-color:var(--groen); color:var(--groen)}
.streep{height:6px; background:repeating-linear-gradient(135deg,
  var(--amber) 0 16px,#0c0d0e 16px 32px); opacity:.85}
.binnen{padding:clamp(16px,3.5vw,30px)}
.klok{
  font-family:var(--mono); font-weight:600; font-variant-numeric:tabular-nums;
  font-size:clamp(52px,15vw,104px); line-height:1; text-align:center;
  letter-spacing:.02em; color:var(--fg); margin:0;
}
.klok.krap{color:var(--rood)}
.onder{text-align:center; color:var(--dim); font-size:12px;
  letter-spacing:.22em; text-transform:uppercase; margin-top:6px}
.vakjes{display:flex; gap:clamp(6px,1.6vw,12px); justify-content:center;
  margin:clamp(18px,4vw,30px) 0 14px; flex-wrap:nowrap}
.vakjes input{
  width:clamp(38px,11vw,74px); height:clamp(52px,15vw,96px); min-width:0;
  background:#0a0b0c; border:1px solid var(--lijn); border-radius:4px;
  color:var(--amber); font-family:var(--mono); font-weight:600;
  font-size:clamp(26px,8vw,46px); text-align:center; caret-color:var(--amber);
  transition:border-color .15s, box-shadow .15s;
}
.vakjes input:focus{outline:none; border-color:var(--amber);
  box-shadow:0 0 0 3px rgba(240,165,0,.18)}
.vakjes input:disabled{opacity:.5}
.rij{display:flex; gap:12px; justify-content:center; flex-wrap:wrap;
  margin-top:8px}
button{
  font-family:var(--display); letter-spacing:.14em; text-transform:uppercase;
  font-size:15px; padding:14px 26px; border-radius:4px; cursor:pointer;
  border:1px solid var(--lijn); background:#0a0b0c; color:var(--fg);
  transition:background .15s, border-color .15s, color .15s;
}
button:hover{border-color:var(--amber)}
button:focus-visible{outline:2px solid var(--amber); outline-offset:2px}
button.hoofd{background:var(--amber); color:#14110a; border-color:var(--amber);
  font-weight:600}
button.hoofd:hover{background:#ffc038}
button.stil{font-family:var(--mono); letter-spacing:0; text-transform:none;
  font-size:13px; padding:10px 14px}
button[disabled]{opacity:.4; cursor:not-allowed}
.pogingen{display:flex; gap:8px; justify-content:center; align-items:center;
  margin-top:18px; color:var(--dim); font-size:12px; letter-spacing:.1em;
  text-transform:uppercase}
.bol{width:10px; height:10px; border-radius:50%; border:1px solid var(--lijn)}
.bol.op{background:var(--rood); border-color:var(--rood)}
.melding{text-align:center; margin-top:16px; min-height:22px; font-size:14px;
  color:var(--dim)}
.melding.fout{color:var(--rood)}
.melding.goed{color:var(--groen)}
.voet{display:flex; justify-content:space-between; align-items:center;
  gap:10px; flex-wrap:wrap;
  padding:10px 16px; border-top:1px solid var(--lijn); background:#101214;
  color:var(--dim); font-size:12px}
.voet button{padding:6px 10px; font-size:12px; letter-spacing:.04em;
  font-family:var(--mono); text-transform:none}
.uitleg{color:var(--dim); font-size:13px; line-height:1.55; text-align:center;
  max-width:52ch; margin:0 auto}
.uitleg strong{color:var(--fg); font-weight:600}
#paneel{border-top:1px solid var(--lijn); background:#0a0b0c; padding:14px 16px}
#paneel label{display:flex; align-items:center; gap:10px; font-size:13px;
  color:var(--dim); margin-bottom:10px; flex-wrap:wrap}
#paneel input{background:#16181a; border:1px solid var(--lijn); color:var(--fg);
  font-family:var(--mono); padding:8px 10px; border-radius:4px; width:120px}
.eind{text-align:center}
.eind h2{font-family:var(--display); font-size:clamp(34px,10vw,64px);
  letter-spacing:.1em; margin:0 0 6px; text-transform:uppercase}
.eind.boem h2{color:var(--rood)}
.eind.veilig h2{color:var(--groen)}
.eind p{color:var(--dim); margin:0 0 18px; font-size:14px; line-height:1.6}
.score{font-size:clamp(28px,8vw,48px); font-weight:600; color:var(--fg);
  font-variant-numeric:tabular-nums}
#flits{position:fixed; inset:0; background:#fff; opacity:0; pointer-events:none;
  z-index:40}
#vuur{position:fixed; inset:0; width:100%; height:100%; pointer-events:none;
  z-index:39; opacity:0}
@keyframes schudden{
  0%,100%{transform:translate(0,0) rotate(0)}
  10%{transform:translate(-9px,5px) rotate(-.7deg)}
  25%{transform:translate(8px,-6px) rotate(.6deg)}
  40%{transform:translate(-7px,-4px) rotate(.4deg)}
  55%{transform:translate(6px,6px) rotate(-.5deg)}
  70%{transform:translate(-4px,3px) rotate(.3deg)}
  85%{transform:translate(3px,-2px) rotate(-.2deg)}
}
.schudt{animation:schudden .7s cubic-bezier(.36,.07,.19,.97)}
@keyframes pols{0%,100%{opacity:1}50%{opacity:.45}}
.polst{animation:pols 1s steps(2,end) infinite}
@media (prefers-reduced-motion:reduce){
  .schudt{animation:none} .polst{animation:none}
}
</style>

<div id="schud">
  <div class="console">
    <div class="band">
      <div class="merk">Operatie <span>/</span> __OPERATIE__</div>
      <div class="chip" id="status">Niet actief</div>
    </div>
    <div class="streep"></div>

    <div class="binnen">
      <div id="scherm-start">
        <p class="klok">__MM____SS__</p>
        <p class="onder">Tijd om te ontmantelen</p>
        <div class="rij" style="margin-top:26px">
          <button class="hoofd" id="start">Start de klok</button>
        </div>
        <p class="uitleg" style="margin-top:22px">
          __VERHAAL__<br><br>
          <strong>Eén code van __AANTAL__ cijfers.</strong> Een foute code
          laat de attrappe afgaan. Zet het geluid aan voor je begint.
        </p>
      </div>

      <div id="scherm-spel" hidden>
        <p class="klok" id="klok">__MM____SS__</p>
        <p class="onder" id="klokonder">Tijd om te ontmantelen</p>
        <div class="vakjes" id="vakjes"></div>
        <div class="rij">
          <button class="hoofd" id="ontmantel">Ontmantelen</button>
          <button id="wissen">Wissen</button>
        </div>
        <div class="pogingen">
          <span>Foute pogingen</span>
          <span class="bol" data-bol="0"></span>
          <span class="bol" data-bol="1"></span>
          <span class="bol" data-bol="2"></span>
        </div>
        <p class="melding" id="melding"></p>
      </div>

      <div id="scherm-eind" hidden class="eind">
        <h2 id="eindtitel">Boem</h2>
        <p id="eindtekst"></p>
        <div id="scoreblok" hidden>
          <p class="onder">Tijd over</p>
          <p class="score" id="score">0:00</p>
        </div>
        <div class="rij" style="margin-top:20px">
          <button class="hoofd" id="opnieuw">Opnieuw proberen</button>
        </div>
      </div>
    </div>

    <div id="paneel" hidden>
      <label>Minuten op de klok
        <input id="pminuten" type="number" min="1" max="60" step="1" value="__MINUTEN__">
      </label>
      <label>Nieuwe code (__AANTAL__ cijfers)
        <input id="pcode" type="text" inputmode="numeric" maxlength="__AANTAL__" placeholder="ongewijzigd">
      </label>
      <div class="rij" style="justify-content:flex-start">
        <button id="pbewaar">Bewaren</button>
        <button id="pherstel">Terug naar de standaardcode</button>
      </div>
      <p class="uitleg" style="text-align:left; margin-top:12px">
        De code blijft op deze computer bewaard. De oefening zelf staat in
        <strong>__STARTBESTAND__</strong>.
      </p>
    </div>

    <div class="voet">
      <span id="voettekst">Druk op Start de klok</span>
      <span>
        <button id="geluid" aria-pressed="true">Geluid aan</button>
        <button id="instel" aria-expanded="false" title="Instellingen voor de leerkracht">Instellingen</button>
      </span>
    </div>
  </div>
</div>

<div id="flits"></div>
<canvas id="vuur"></canvas>

<script>
(function(){
  "use strict";
  var SLEUTEL   = __SLEUTEL__;        // kengetal van de code, niet de code
  var AANTAL    = __AANTAL__;
  var MINUTEN   = __MINUTEN__;
  var STRAF     = __STRAF__;          // seconden die een foute code kost
  var BEWAARD   = "nachtuil";

  // ---- het kengetal (FNV-1a), hetzelfde als in antwoorden.py
  function kengetal(tekst){
    var h = 2166136261;
    for (var i = 0; i < tekst.length; i++){
      h = Math.imul(h ^ tekst.charCodeAt(i), 16777619) >>> 0;
    }
    return h >>> 0;
  }

  function lees(){
    try { return JSON.parse(localStorage.getItem(BEWAARD) || "{}") || {}; }
    catch (e) { return {}; }
  }
  function schrijf(o){
    try { localStorage.setItem(BEWAARD, JSON.stringify(o)); } catch (e) {}
  }
  var opgeslagen = lees();
  if (typeof opgeslagen.sleutel === "number") { SLEUTEL = opgeslagen.sleutel; }
  if (typeof opgeslagen.minuten === "number" && opgeslagen.minuten > 0) {
    MINUTEN = opgeslagen.minuten;
  }

  var $ = function(id){ return document.getElementById(id); };
  var schermStart = $("scherm-start"), schermSpel = $("scherm-spel"),
      schermEind = $("scherm-eind"), klok = $("klok"), klokonder = $("klokonder"),
      melding = $("melding"), status = $("status"), voettekst = $("voettekst"),
      vakjes = $("vakjes"), schud = $("schud");

  var rest = MINUTEN * 60, loopt = false, fout = 0, tikker = null, beginTijd = 0;

  function tijdTekst(s){
    s = Math.max(0, Math.round(s));
    var m = Math.floor(s / 60), r = s % 60;
    return m + ":" + (r < 10 ? "0" : "") + r;
  }
  function toonKlok(){
    klok.textContent = tijdTekst(rest);
    var krap = rest <= 60;
    klok.classList.toggle("krap", krap);
    klok.classList.toggle("polst", krap && loopt);
    klokonder.textContent = krap ? "Schiet op" : "Tijd om te ontmantelen";
  }

  // ================= geluid =================
  var ac = null, bron = null, aan = true, drone = null, droneGain = null,
      volgendeTik = 0, planner = null, sfeer = null, sfeerGain = null;

  function maakAudio(){
    if (ac) { return; }
    var AC = window.AudioContext || window.webkitAudioContext;
    if (!AC) { return; }
    ac = new AC();
    bron = ac.createGain(); bron.gain.value = 0.9; bron.connect(ac.destination);

    droneGain = ac.createGain(); droneGain.gain.value = 0.0;
    var filter = ac.createBiquadFilter();
    filter.type = "lowpass"; filter.frequency.value = 220; filter.Q.value = 6;
    droneGain.connect(filter); filter.connect(bron);
    drone = [];
    [41.2, 41.8, 82.4].forEach(function(f, i){
      var o = ac.createOscillator();
      o.type = i === 2 ? "triangle" : "sawtooth";
      o.frequency.value = f;
      var g = ac.createGain(); g.gain.value = i === 2 ? 0.25 : 0.5;
      o.connect(g); g.connect(droneGain); o.start();
      drone.push(o);
    });
    var lfo = ac.createOscillator(); lfo.frequency.value = 0.08;
    var lfoG = ac.createGain(); lfoG.gain.value = 90;
    lfo.connect(lfoG); lfoG.connect(filter.frequency); lfo.start();

    sfeerGain = ac.createGain(); sfeerGain.gain.value = 0;
    sfeerGain.connect(bron);
    sfeer = ac.createOscillator();
    sfeer.type = "sine"; sfeer.frequency.value = 1480;
    sfeer.connect(sfeerGain); sfeer.start();
  }

  function ruis(duur){
    var n = Math.floor(ac.sampleRate * duur);
    var buf = ac.createBuffer(1, n, ac.sampleRate);
    var d = buf.getChannelData(0);
    for (var i = 0; i < n; i++){ d[i] = Math.random() * 2 - 1; }
    var s = ac.createBufferSource(); s.buffer = buf; return s;
  }

  function tik(t, hard){
    if (!ac) { return; }
    var o = ac.createOscillator(), gn = ac.createGain();
    o.type = "sine"; o.frequency.setValueAtTime(hard ? 150 : 110, t);
    o.frequency.exponentialRampToValueAtTime(48, t + 0.09);
    gn.gain.setValueAtTime(0.0001, t);
    gn.gain.exponentialRampToValueAtTime(hard ? 0.5 : 0.32, t + 0.004);
    gn.gain.exponentialRampToValueAtTime(0.0001, t + 0.16);
    o.connect(gn); gn.connect(bron); o.start(t); o.stop(t + 0.2);

    var k = ruis(0.05), kf = ac.createBiquadFilter(), kg = ac.createGain();
    kf.type = "bandpass"; kf.frequency.value = 2600; kf.Q.value = 1.4;
    kg.gain.setValueAtTime(0.14, t);
    kg.gain.exponentialRampToValueAtTime(0.0001, t + 0.05);
    k.connect(kf); kf.connect(kg); kg.connect(bron); k.start(t);
  }

  function tempo(){
    // hoe minder tijd, hoe sneller het tikt
    var deel = Math.min(1, Math.max(0, 1 - rest / (MINUTEN * 60)));
    return 1.0 - 0.72 * deel * deel;
  }

  function plan(){
    if (!ac || !loopt) { return; }
    var nu = ac.currentTime;
    while (volgendeTik < nu + 0.25){
      if (volgendeTik < nu) { volgendeTik = nu + 0.02; }
      tik(volgendeTik, rest <= 60);
      volgendeTik += tempo();
    }
  }

  function geluidAan(ja){
    aan = ja;
    var b = $("geluid");
    b.textContent = ja ? "Geluid aan" : "Geluid uit";
    b.setAttribute("aria-pressed", ja ? "true" : "false");
    if (ac && bron){
      bron.gain.setTargetAtTime(ja ? 0.9 : 0, ac.currentTime, 0.05);
    }
  }

  function startMuziek(){
    maakAudio();
    if (!ac) { return; }
    if (ac.state === "suspended") { ac.resume(); }
    droneGain.gain.setTargetAtTime(0.5, ac.currentTime, 1.5);
    volgendeTik = ac.currentTime + 0.1;
    planner = setInterval(plan, 120);
  }

  function stopMuziek(){
    if (planner) { clearInterval(planner); planner = null; }
    if (!ac) { return; }
    droneGain.gain.setTargetAtTime(0, ac.currentTime, 0.3);
    sfeerGain.gain.setTargetAtTime(0, ac.currentTime, 0.3);
  }

  function knal(){
    if (!ac) { return; }
    var t = ac.currentTime;
    var n = ruis(2.6), f = ac.createBiquadFilter(), gn = ac.createGain();
    f.type = "lowpass";
    f.frequency.setValueAtTime(3200, t);
    f.frequency.exponentialRampToValueAtTime(60, t + 1.8);
    gn.gain.setValueAtTime(1.0, t);
    gn.gain.exponentialRampToValueAtTime(0.0001, t + 2.4);
    n.connect(f); f.connect(gn); gn.connect(bron); n.start(t);

    var o = ac.createOscillator(), og = ac.createGain();
    o.type = "sine";
    o.frequency.setValueAtTime(90, t);
    o.frequency.exponentialRampToValueAtTime(22, t + 1.2);
    og.gain.setValueAtTime(0.9, t);
    og.gain.exponentialRampToValueAtTime(0.0001, t + 1.6);
    o.connect(og); og.connect(bron); o.start(t); o.stop(t + 1.7);
  }

  function veiligGeluid(){
    if (!ac) { return; }
    var t = ac.currentTime;
    [392.0, 523.25, 659.25, 783.99].forEach(function(f, i){
      var o = ac.createOscillator(), gn = ac.createGain();
      o.type = "triangle"; o.frequency.value = f;
      var b = t + i * 0.13;
      gn.gain.setValueAtTime(0.0001, b);
      gn.gain.exponentialRampToValueAtTime(0.22, b + 0.03);
      gn.gain.exponentialRampToValueAtTime(0.0001, b + 1.3);
      o.connect(gn); gn.connect(bron); o.start(b); o.stop(b + 1.4);
    });
  }

  // ================= de invoervakjes =================
  var inputs = [];
  for (var i = 0; i < AANTAL; i++){
    var inp = document.createElement("input");
    inp.type = "text"; inp.inputMode = "numeric"; inp.maxLength = 1;
    inp.autocomplete = "off"; inp.id = "cijfer" + i;
    inp.setAttribute("aria-label", "Cijfer " + (i + 1));
    vakjes.appendChild(inp); inputs.push(inp);
  }
  vakjes.addEventListener("input", function(e){
    var t = e.target;
    t.value = t.value.replace(/[^0-9]/g, "").slice(0, 1);
    var i = inputs.indexOf(t);
    if (t.value && i > -1 && i < AANTAL - 1) { inputs[i + 1].focus(); }
    melding.textContent = ""; melding.className = "melding";
  });
  vakjes.addEventListener("keydown", function(e){
    var i = inputs.indexOf(e.target);
    if (i < 0) { return; }
    if (e.key === "Backspace" && !e.target.value && i > 0){
      inputs[i - 1].focus(); inputs[i - 1].value = ""; e.preventDefault();
    } else if (e.key === "ArrowLeft" && i > 0){ inputs[i - 1].focus(); }
    else if (e.key === "ArrowRight" && i < AANTAL - 1){ inputs[i + 1].focus(); }
    else if (e.key === "Enter"){ probeer(); }
  });
  vakjes.addEventListener("paste", function(e){
    var tekst = (e.clipboardData || window.clipboardData).getData("text") || "";
    var cijfers = tekst.replace(/[^0-9]/g, "").slice(0, AANTAL);
    if (!cijfers) { return; }
    e.preventDefault();
    for (var k = 0; k < AANTAL; k++){ inputs[k].value = cijfers[k] || ""; }
    inputs[Math.min(cijfers.length, AANTAL - 1)].focus();
  });

  function ingetikt(){
    return inputs.map(function(x){ return x.value; }).join("");
  }
  function wis(){
    inputs.forEach(function(x){ x.value = ""; });
    inputs[0].focus();
  }

  // ================= de explosie =================
  var canvas = $("vuur"), ctx = canvas.getContext("2d"), deeltjes = [], bezig = false;
  function pasAan(){
    canvas.width = window.innerWidth; canvas.height = window.innerHeight;
  }
  window.addEventListener("resize", pasAan); pasAan();

  var vuurbal = 0, ring = 0, midden = {x:0, y:0};

  function vlam(){
    midden.x = canvas.width / 2;
    midden.y = canvas.height / 2;
    vuurbal = 1; ring = 0;
    deeltjes = [];
    // vonken: snel en ver, met een staart
    for (var i = 0; i < 180; i++){
      var hoek = Math.random() * Math.PI * 2;
      var snel = 6 + Math.random() * 26;
      deeltjes.push({
        x: midden.x, y: midden.y,
        vx: Math.cos(hoek) * snel, vy: Math.sin(hoek) * snel - 3,
        r: 1.5 + Math.random() * 3.5, leven: 1, verval: 0.012 + Math.random() * 0.012,
        soort: "vonk",
        kleur: Math.random() < 0.55 ? "255,214,120" : "255,150,40"
      });
    }
    // rook: traag, donker, blijft hangen
    for (var j = 0; j < 70; j++){
      var h2 = Math.random() * Math.PI * 2;
      var s2 = 1 + Math.random() * 7;
      deeltjes.push({
        x: midden.x + (Math.random() - 0.5) * 60,
        y: midden.y + (Math.random() - 0.5) * 60,
        vx: Math.cos(h2) * s2, vy: Math.sin(h2) * s2 - 1.2,
        r: 16 + Math.random() * 42, leven: 1, verval: 0.006 + Math.random() * 0.006,
        soort: "rook", kleur: "90,78,70"
      });
    }
    canvas.style.opacity = "1";
    if (!bezig){ bezig = true; requestAnimationFrame(teken); }
  }

  function teken(){
    ctx.clearRect(0, 0, canvas.width, canvas.height);

    // de rook eerst, gewoon over elkaar
    ctx.globalCompositeOperation = "source-over";
    var levend = 0, i, p;
    for (i = 0; i < deeltjes.length; i++){
      p = deeltjes[i];
      if (p.leven <= 0 || p.soort !== "rook") { continue; }
      levend++;
      p.x += p.vx; p.y += p.vy;
      p.vy += 0.05; p.vx *= 0.97; p.vy *= 0.97;
      p.r *= 1.012;
      p.leven -= p.verval;
      ctx.globalAlpha = Math.max(0, p.leven) * 0.5;
      ctx.fillStyle = "rgb(" + p.kleur + ")";
      ctx.beginPath();
      ctx.arc(p.x, p.y, p.r, 0, Math.PI * 2);
      ctx.fill();
    }

    // en dan alles wat licht geeft, optellend
    ctx.globalCompositeOperation = "lighter";

    if (vuurbal > 0){
      var straal = (1.15 - vuurbal) * Math.min(canvas.width, canvas.height) * 0.55 + 40;
      var g = ctx.createRadialGradient(midden.x, midden.y, 0, midden.x, midden.y, straal);
      g.addColorStop(0, "rgba(255,255,240," + (vuurbal * 0.95) + ")");
      g.addColorStop(0.25, "rgba(255,196,80," + (vuurbal * 0.8) + ")");
      g.addColorStop(0.6, "rgba(226,88,16," + (vuurbal * 0.45) + ")");
      g.addColorStop(1, "rgba(120,30,0,0)");
      ctx.globalAlpha = 1;
      ctx.fillStyle = g;
      ctx.beginPath();
      ctx.arc(midden.x, midden.y, straal, 0, Math.PI * 2);
      ctx.fill();
      vuurbal -= 0.035;
      levend++;
    }

    if (ring < 1){
      var rr = ring * Math.max(canvas.width, canvas.height) * 0.8;
      ctx.globalAlpha = Math.max(0, 1 - ring) * 0.55;
      ctx.strokeStyle = "rgba(255,236,200,1)";
      ctx.lineWidth = Math.max(1, 26 * (1 - ring));
      ctx.beginPath();
      ctx.arc(midden.x, midden.y, rr, 0, Math.PI * 2);
      ctx.stroke();
      ring += 0.045;
      levend++;
    }

    for (i = 0; i < deeltjes.length; i++){
      p = deeltjes[i];
      if (p.leven <= 0 || p.soort !== "vonk") { continue; }
      levend++;
      var vx = p.x, vy = p.y;
      p.x += p.vx; p.y += p.vy;
      p.vy += 0.22; p.vx *= 0.978; p.vy *= 0.978;
      p.leven -= p.verval;
      ctx.globalAlpha = Math.max(0, p.leven);
      ctx.strokeStyle = "rgba(" + p.kleur + ",1)";
      ctx.lineCap = "round";
      ctx.lineWidth = p.r * (0.3 + p.leven);
      ctx.beginPath();
      ctx.moveTo(vx, vy);
      ctx.lineTo(p.x, p.y);
      ctx.stroke();
    }

    ctx.globalAlpha = 1;
    ctx.globalCompositeOperation = "source-over";
    if (levend > 0){ requestAnimationFrame(teken); }
    else { bezig = false; canvas.style.opacity = "0"; ctx.clearRect(0,0,canvas.width,canvas.height); }
  }

  function flits(){
    var f = $("flits");
    f.style.transition = "none"; f.style.opacity = "0.92";
    requestAnimationFrame(function(){
      f.style.transition = "opacity .65s ease-out"; f.style.opacity = "0";
    });
  }

  // ================= de klok =================
  function tel(){
    rest -= 1;
    if (rest <= 0){ rest = 0; toonKlok(); ontploft("tijd"); return; }
    toonKlok();
    if (ac && rest <= 30){
      sfeerGain.gain.setTargetAtTime(0.012, ac.currentTime, 2);
    }
  }

  function start(){
    opgeslagen = lees();
    if (typeof opgeslagen.minuten === "number" && opgeslagen.minuten > 0){
      MINUTEN = opgeslagen.minuten;
    }
    rest = MINUTEN * 60; fout = 0; loopt = true; beginTijd = Date.now();
    document.querySelectorAll(".bol").forEach(function(b){
      b.classList.remove("op");
    });
    schermStart.hidden = true; schermEind.hidden = true; schermSpel.hidden = false;
    status.textContent = "Scherp"; status.className = "chip leeft";
    voettekst.textContent = "De klok loopt";
    melding.textContent = ""; melding.className = "melding";
    inputs.forEach(function(x){ x.disabled = false; });
    wis(); toonKlok();
    startMuziek();
    if (tikker) { clearInterval(tikker); }
    tikker = setInterval(tel, 1000);
  }

  function stop(){
    loopt = false;
    if (tikker){ clearInterval(tikker); tikker = null; }
    stopMuziek();
    klok.classList.remove("polst");
  }

  function ontploft(waarom){
    stop();
    flits(); vlam(); knal();
    schud.classList.remove("schudt");
    void schud.offsetWidth;
    schud.classList.add("schudt");
    status.textContent = "Afgegaan"; status.className = "chip";
    voettekst.textContent = "Afgegaan";
    schermSpel.hidden = true;
    schermEind.hidden = false;
    schermEind.className = "eind boem";
    $("eindtitel").textContent = "Boem";
    $("scoreblok").hidden = true;
    $("eindtekst").textContent = waarom === "tijd"
      ? "De tijd is op. De attrappe is afgegaan — iedereen ligt in het gras."
      : "Verkeerde code. De attrappe is afgegaan. Reken je dossiers opnieuw na.";
    $("opnieuw").textContent = "Opnieuw proberen";
    $("opnieuw").focus();
  }

  function ontmanteld(){
    var over = rest;
    stop();
    status.textContent = "Veilig"; status.className = "chip klaar";
    voettekst.textContent = "Ontmanteld";
    veiligGeluid();
    schermSpel.hidden = true;
    schermEind.hidden = false;
    schermEind.className = "eind veilig";
    $("eindtitel").textContent = "Ontmanteld";
    $("eindtekst").textContent =
      "De code klopte. Noteer de tijd die overbleef — dat is jullie score.";
    $("scoreblok").hidden = false;
    $("score").textContent = tijdTekst(over);
    $("opnieuw").textContent = "Opnieuw";
    $("opnieuw").focus();
  }

  function probeer(){
    if (!loopt) { return; }
    var code = ingetikt();
    if (code.length < AANTAL){
      melding.textContent = "Vul alle " + AANTAL + " cijfers in.";
      melding.className = "melding fout";
      return;
    }
    if (kengetal(code) === SLEUTEL){ ontmanteld(); return; }
    fout++;
    var bol = document.querySelector('.bol[data-bol="' + (fout - 1) + '"]');
    if (bol) { bol.classList.add("op"); }
    ontploft("code");
  }

  // ================= knoppen =================
  $("start").addEventListener("click", function(){ geluidAan(aan); start(); });
  $("ontmantel").addEventListener("click", probeer);
  $("wissen").addEventListener("click", wis);
  $("opnieuw").addEventListener("click", function(){
    if (fout >= 1 && rest > 0 && fout <= 3){
      // de klok loopt verder, maar een foute code kost tijd
      rest = Math.max(1, rest - STRAF);
    }
    if (rest <= 0){ start(); return; }
    schermEind.hidden = true; schermSpel.hidden = false;
    loopt = true; beginTijd = Date.now();
    status.textContent = "Scherp"; status.className = "chip leeft";
    voettekst.textContent = "De klok loopt";
    melding.textContent = "Je verloor " + STRAF + " seconden.";
    melding.className = "melding fout";
    wis(); toonKlok(); startMuziek();
    if (tikker) { clearInterval(tikker); }
    tikker = setInterval(tel, 1000);
  });
  $("geluid").addEventListener("click", function(){ geluidAan(!aan); });
  $("instel").addEventListener("click", function(){
    var p = $("paneel");
    p.hidden = !p.hidden;
    this.setAttribute("aria-expanded", p.hidden ? "false" : "true");
    if (!p.hidden) { $("pminuten").focus(); }
  });
  $("pbewaar").addEventListener("click", function(){
    var o = lees();
    var m = parseInt($("pminuten").value, 10);
    if (m > 0 && m <= 60){ o.minuten = m; MINUTEN = m; }
    var c = ($("pcode").value || "").replace(/[^0-9]/g, "");
    if (c.length === AANTAL){ o.sleutel = kengetal(c); SLEUTEL = o.sleutel; }
    schrijf(o);
    $("pcode").value = "";
    if (!loopt){ rest = MINUTEN * 60; klok.textContent = tijdTekst(rest); }
    voettekst.textContent = "Instellingen bewaard";
  });
  $("pherstel").addEventListener("click", function(){
    var o = lees(); delete o.sleutel; schrijf(o);
    SLEUTEL = __SLEUTEL__;
    voettekst.textContent = "Standaardcode staat terug";
  });

  toonKlok();
  document.querySelectorAll(".klok").forEach(function(k){
    k.textContent = tijdTekst(MINUTEN * 60);
  });
})();
</script>
'''


def bouw():
    mm = g.PAGINA_MINUTEN
    vervang = {
        '__PAGINATITEL__': g.PAGINA_TITEL,
        '__OPERATIE__': g.OPERATIE,
        '__VERHAAL__': g.VERHAAL,
        '__SLEUTEL__': str(a.CODE_SLEUTEL),
        '__AANTAL__': str(g.AANTAL_CIJFERS),
        '__MINUTEN__': str(mm),
        '__STRAF__': str(g.STRAF_SECONDEN),
        '__STARTBESTAND__': g.STARTBESTAND,
        '__MM__': str(mm),
        '__SS__': ':00',
    }
    tekst = SJABLOON
    for sleutel, waarde in vervang.items():
        tekst = tekst.replace(sleutel, waarde)
    assert '__' not in tekst.replace('__proto__', ''), (
        'er staat nog een plaatshouder in de pagina')
    assert a.CODE not in tekst, (
        'DE CODE STAAT LEESBAAR IN DE PAGINA — dan plukt de eerste de beste '
        'hem met Ctrl+U uit de broncode')
    return tekst


if __name__ == '__main__':
    with open(UIT, 'w', encoding='utf-8') as f:
        f.write(bouw())
    print('geschreven:', UIT)
    print(f'  {len(bouw())} tekens, één bestand, geen bibliotheken')
    print(f'  kengetal in de pagina: {a.CODE_SLEUTEL}')

// 스노워(Snower, 옛 이름 약실 어둠길) 소리 (2026-12-08). 소리 파일 없이 WebAudio로 그 자리에서 만든다.
// - 한 번 나는 소리: YSFX.play("shotgun") 처럼 이름으로 부른다
// - 이어지는 소리(보드 윙윙·눈 스치는 소리·선로 긁힘·바람·충전·눈사태): 매 프레임 YSFX.loops(상태)로 크기와 높이를 맞춘다
// dark.html(게임)과 sfx.html(소리 시험 페이지)이 함께 쓴다
(function(){
"use strict";
const Y = { ac:null, muted:false, names:[] };
let master, bus, loopBus, white, brown, L = null;

function makeNoise(seconds, kind){
  const ac = Y.ac, n = Math.floor(ac.sampleRate*seconds), b = ac.createBuffer(1, n, ac.sampleRate), d = b.getChannelData(0);
  let last = 0;
  for (let i = 0; i < n; i++){
    const w = Math.random()*2 - 1;
    if (kind === "brown"){ last = (last + .02*w)/1.02; d[i] = last*3.5; }   // 낮은 소리가 많은 잡음(우르릉)
    else d[i] = w;
  }
  return b;
}

Y.init = function(){
  if (Y.ac){ if (Y.ac.state === "suspended") Y.ac.resume(); return; }
  try {
    const ac = Y.ac = new (window.AudioContext || window.webkitAudioContext)();
    // 모든 소리 → 압축기(갑자기 커지는 소리를 눌러 깨지지 않게) → 전체 크기 → 스피커
    const comp = ac.createDynamicsCompressor();
    comp.threshold.value = -14; comp.knee.value = 10; comp.ratio.value = 5; comp.attack.value = .003; comp.release.value = .2;
    master = ac.createGain(); master.gain.value = Y.muted ? 0 : .9;
    comp.connect(master).connect(ac.destination);
    bus = ac.createGain(); bus.gain.value = 1; bus.connect(comp);
    loopBus = ac.createGain(); loopBus.gain.value = 1; loopBus.connect(comp);
    white = makeNoise(2, "white"); brown = makeNoise(4, "brown");
    buildLoops();
  } catch(e){ Y.ac = null; }
};
// 나가는 소리를 엿보는 분석기(시험 페이지의 파형 그림, 자동 확인용)
Y.analyser = function(){
  if (!Y.ac) return null;
  if (!Y._an){ Y._an = Y.ac.createAnalyser(); Y._an.fftSize = 2048; master.connect(Y._an); }
  return Y._an;
};
Y.setMuted = function(m){
  Y.muted = m;
  if (Y.ac) master.gain.setTargetAtTime(m ? 0 : .9, Y.ac.currentTime, .02);
};
// 탭을 가리면 소리를 멈춘다(이어지는 소리가 계속 나지 않게)
document.addEventListener("visibilitychange", () => {
  if (!Y.ac) return;
  if (document.hidden) Y.ac.suspend(); else Y.ac.resume();
});

// ---------- 한 번 나는 소리의 재료 ----------
// 잡음: 필터를 거치며 주파수가 f0→f1로 옮겨 가고, a초 만에 커졌다가 dur 동안 줄어든다
function nz(o){
  const ac = Y.ac, t = ac.currentTime + (o.delay || 0), dur = o.dur, a = o.a || .003;
  const src = ac.createBufferSource(); src.buffer = o.brown ? brown : white;
  src.playbackRate.value = o.rate || 1;
  const f = ac.createBiquadFilter(); f.type = o.type || "bandpass"; f.Q.value = o.q == null ? 1 : o.q;
  f.frequency.setValueAtTime(o.f0, t);
  if (o.f1 && o.f1 !== o.f0) f.frequency.exponentialRampToValueAtTime(o.f1, t + dur);
  const g = ac.createGain();
  g.gain.setValueAtTime(.0001, t); g.gain.exponentialRampToValueAtTime(o.vol, t + a);
  g.gain.exponentialRampToValueAtTime(.0001, t + dur);
  src.connect(f).connect(g).connect(bus);
  src.start(t, Math.random()*1.5); src.stop(t + dur + .02);
}
// 음: 파형 type, 높이 f0→f1, a초 만에 커졌다가 dur 동안 줄어든다
function os(o){
  const ac = Y.ac, t = ac.currentTime + (o.delay || 0), dur = o.dur, a = o.a || .003;
  const v = ac.createOscillator(); v.type = o.type || "sine";
  v.frequency.setValueAtTime(o.f0, t);
  if (o.f1 && o.f1 !== o.f0) v.frequency.exponentialRampToValueAtTime(o.f1, t + (o.bend || dur));
  if (o.detune) v.detune.value = o.detune;
  let out = v;
  if (o.lp){ const f = ac.createBiquadFilter(); f.type = "lowpass"; f.frequency.value = o.lp; f.Q.value = o.q || .7; v.connect(f); out = f; }
  const g = ac.createGain();
  g.gain.setValueAtTime(.0001, t); g.gain.exponentialRampToValueAtTime(o.vol, t + a);
  g.gain.exponentialRampToValueAtTime(.0001, t + dur);
  out.connect(g).connect(bus);
  v.start(t); v.stop(t + dur + .02);
}
const r = (a, b) => a + Math.random()*(b - a);   // 같은 소리도 조금씩 다르게 (높이 흔들기)

// ---------- 한 번 나는 소리 ----------
const SFX = {
  // 샷건: 날카로운 터짐 + 낮은 쿵 + 짧은 울림 꼬리
  shotgun(){ const k = r(.94, 1.06);
    nz({ type:"highpass", f0:2500*k, q:.7, vol:.55, dur:.07 });
    nz({ type:"lowpass", f0:1400*k, f1:180, q:.8, vol:.75, dur:.38, a:.002 });
    os({ type:"sine", f0:150*k, f1:38, dur:.22, vol:.55, bend:.12 });
    nz({ type:"bandpass", f0:700, q:.6, vol:.08, dur:.6, a:.05, delay:.04 }); },
  empty(){ os({ type:"square", f0:1800, f1:1700, dur:.025, vol:.06, lp:4000 }); os({ type:"square", f0:1200, dur:.02, vol:.04, lp:3000, delay:.05 }); },
  // 장전: 금속이 맞물리는 두 번의 짧은 딸깍
  refill(){ nz({ type:"bandpass", f0:3400, q:3, vol:.2, dur:.035 }); nz({ type:"bandpass", f0:2200, q:4, vol:.16, dur:.05, delay:.06 }); },
  hit(){ os({ type:"square", f0:r(600,680), f1:260, dur:.06, vol:.08, lp:2500 }); nz({ type:"bandpass", f0:1200, q:1.5, vol:.15, dur:.05 }); },
  kill(){ nz({ type:"lowpass", f0:900, f1:120, q:.9, vol:.4, dur:.3 }); os({ type:"triangle", f0:240, f1:50, dur:.25, vol:.2 }); nz({ type:"bandpass", f0:2600, q:2, vol:.1, dur:.08, delay:.02 }); },
  hurt(){ os({ type:"sawtooth", f0:240, f1:70, dur:.28, vol:.16, lp:1400 }); nz({ type:"lowpass", f0:600, q:.8, vol:.35, dur:.18 }); os({ type:"sine", f0:90, f1:45, dur:.2, vol:.35 }); },
  // 착지: 보드가 눈을 누르는 쿵 + 눈 사각거림
  land(){ os({ type:"sine", f0:130, f1:48, dur:.16, vol:.4 }); nz({ type:"lowpass", f0:1800, f1:500, q:.6, vol:.25, dur:.16 }); nz({ type:"highpass", f0:4000, q:.5, vol:.06, dur:.12, delay:.01 }); },
  // 보드 분사(2단 점프): 아래로 뿜는 쉭 + 올라가는 음
  jump2(){ nz({ type:"bandpass", f0:600, f1:2600, q:.9, vol:.22, dur:.18, a:.01 }); os({ type:"triangle", f0:300, f1:900, dur:.14, vol:.06 }); os({ type:"sine", f0:110, f1:70, dur:.1, vol:.15 }); },
  // 활공 날개 펴짐 / 벽 붙기: 천이 펄럭
  grab(){ nz({ type:"bandpass", f0:900, f1:500, q:1.4, vol:.4, dur:.1, a:.008 }); nz({ type:"bandpass", f0:1300, f1:700, q:1.4, vol:.22, dur:.08, delay:.07 }); },
  dive(){ nz({ type:"bandpass", f0:2400, f1:500, q:.8, vol:.2, dur:.25, a:.02 }); os({ type:"sine", f0:800, f1:200, dur:.22, vol:.05 }); },
  // 충전 가속: 쿵 하고 밀려 나가는 바람 + 솟는 음
  boost(){ os({ type:"sine", f0:100, f1:45, dur:.25, vol:.45 }); nz({ type:"bandpass", f0:400, f1:3000, q:.7, vol:.32, dur:.35, a:.01 });
    os({ type:"sawtooth", f0:140, f1:700, dur:.22, vol:.07, lp:2400 }); os({ type:"square", f0:280, f1:1400, dur:.18, vol:.025, lp:3000, delay:.02 }); },
  // 들이받기: 몸통 박치기 쿵 + 부서지는 소리 + 금속 땡
  ram(){ os({ type:"sine", f0:110, f1:40, dur:.2, vol:.6 }); nz({ type:"lowpass", f0:1600, f1:300, q:1, vol:.5, dur:.22 });
    os({ type:"square", f0:r(330,380), f1:180, dur:.12, vol:.06, lp:2000 }); nz({ type:"bandpass", f0:3000, q:3, vol:.12, dur:.1, delay:.01 }); },
  rumble(){ nz({ brown:true, type:"lowpass", f0:220, f1:80, q:.7, vol:.9, dur:.9, a:.08 }); os({ type:"sine", f0:50, f1:32, dur:.8, vol:.3, a:.05 }); },
  // 셔터 닫힘/열림: 무거운 쾅 + 쇠가 울리는 여운
  gate(){ nz({ type:"lowpass", f0:700, f1:120, q:.9, vol:.6, dur:.35 }); os({ type:"square", f0:95, f1:60, dur:.3, vol:.12, lp:600 });
    os({ type:"sine", f0:220, dur:.9, vol:.06, a:.004, delay:.02 }); os({ type:"sine", f0:331, dur:.7, vol:.04, delay:.02 }); os({ type:"sine", f0:587, dur:.45, vol:.025, delay:.02 }); },
  stab(){ nz({ type:"bandpass", f0:2800, q:2, vol:.22, dur:.06 }); os({ type:"triangle", f0:320, f1:110, dur:.1, vol:.1 }); },
  step(){ nz({ type:"bandpass", f0:300, q:2, vol:.06, dur:.04 }); },
  throw(){ nz({ type:"bandpass", f0:900, f1:2200, q:1.3, vol:.26, dur:.12 }); },
  flare(){ nz({ type:"highpass", f0:2400, q:.6, vol:.12, dur:.5, a:.02 }); os({ type:"sine", f0:900, f1:500, dur:.3, vol:.04 }); },
  smoke(){ nz({ type:"bandpass", f0:500, q:.4, vol:.3, dur:.6, a:.03 }); },
  grav(){ os({ type:"sine", f0:220, f1:660, dur:.18, vol:.08 }); os({ type:"triangle", f0:660, f1:330, dur:.22, vol:.05, delay:.06 }); },
  screech(){ os({ type:"sawtooth", f0:900, f1:1500, dur:.18, vol:.06, lp:3500 }); os({ type:"square", f0:1300, f1:700, dur:.2, vol:.04, lp:3000, delay:.05 }); },
  huh(){ os({ type:"triangle", f0:420, f1:620, dur:.15, vol:.06 }); },
  alarm(){ os({ type:"square", f0:880, dur:.1, vol:.07, lp:3000 }); os({ type:"square", f0:660, dur:.1, vol:.07, lp:3000, delay:.12 }); },
  eshot(){ nz({ type:"bandpass", f0:2000, q:.9, vol:.25, dur:.1 }); os({ type:"sine", f0:180, f1:70, dur:.08, vol:.15 }); },
  pickup(){ os({ type:"sine", f0:620, f1:1250, dur:.09, vol:.1 }); os({ type:"sine", f0:930, f1:1860, dur:.12, vol:.08, delay:.08 }); },
  lantern(){ os({ type:"sine", f0:440, f1:880, dur:.15, vol:.08 }); os({ type:"sine", f0:660, f1:1320, dur:.2, vol:.06, delay:.1 }); },
  // 쓰러짐 보고서가 한 줄 찍힐 때: 짧은 자판 딸깍
  type(){ nz({ type:"bandpass", f0:r(2600,3400), q:2.5, vol:.07, dur:.025 }); os({ type:"square", f0:r(180,220), dur:.015, vol:.012, lp:1200 }); },
  // 경비 로봇·수호기 (2026-12-09)
  // 기관총 한 발: 짧고 마른 딱 소리 (연사라 작게)
  mg(){ nz({ type:"bandpass", f0:r(1500,1900), q:1.2, vol:.13, dur:.045 }); os({ type:"square", f0:r(140,170), f1:70, dur:.04, vol:.05, lp:900 }); },
  // 총열이 돌기 시작: 올라가는 모터 소리
  spin(){ os({ type:"sawtooth", f0:120, f1:640, dur:.5, vol:.05, lp:1800 }); os({ type:"square", f0:60, f1:320, dur:.5, vol:.025, lp:900 }); },
  // 로봇이 알아챔: 짧은 두 번 삑
  beep(){ os({ type:"square", f0:1320, dur:.06, vol:.05, lp:4000 }); os({ type:"square", f0:1760, dur:.07, vol:.05, lp:4000, delay:.08 }); },
  // 폭발: 낮은 쿵 + 거친 잡음
  boom(){ nz({ brown:true, type:"lowpass", f0:900, f1:90, q:.6, vol:.8, dur:.6, a:.005 }); os({ type:"sine", f0:90, f1:38, dur:.5, vol:.3 }); nz({ type:"bandpass", f0:2400, f1:600, q:.8, vol:.15, dur:.25 }); },
  // 메뉴 고르기 (2026-12-09): 짧고 작은 딸깍
  tick(){ os({ type:"triangle", f0:1100, f1:880, dur:.035, vol:.05, lp:3500 }); },
  win(){ os({ type:"sine", f0:523, f1:1046, dur:.3, vol:.1 }); os({ type:"sine", f0:659, f1:1318, dur:.3, vol:.08, delay:.15 }); os({ type:"sine", f0:784, f1:1568, dur:.4, vol:.08, delay:.3 }); },
};
Y.names = Object.keys(SFX);
Y.play = function(n){
  if (!Y.ac || Y.muted || !SFX[n]) return;
  try { SFX[n](); } catch(e){}
};

// ---------- 이어지는 소리 ----------
// 노드를 한 번 만들어 계속 켜 두고, 크기(gain)와 높이·필터만 매 프레임 부드럽게 옮긴다
function noiseLoop(buf, type, f, q){
  const ac = Y.ac, src = ac.createBufferSource(); src.buffer = buf; src.loop = true;
  const fl = ac.createBiquadFilter(); fl.type = type; fl.frequency.value = f; fl.Q.value = q;
  const g = ac.createGain(); g.gain.value = 0;
  src.connect(fl).connect(g).connect(loopBus); src.start(0, Math.random()*1.5);
  return { f:fl, g };
}
function buildLoops(){
  const ac = Y.ac;
  L = {};
  // 보드 윙윙: 톱니파 두 개(살짝 어긋나 맥놀이) + 한 옥타브 아래 사인 → 저역 필터. 빠를수록 높고 밝아진다
  {
    const f = ac.createBiquadFilter(); f.type = "lowpass"; f.frequency.value = 400; f.Q.value = 4;
    const g = ac.createGain(); g.gain.value = 0;
    const o1 = ac.createOscillator(), o2 = ac.createOscillator(), sub = ac.createOscillator(), whine = ac.createOscillator();
    o1.type = "sawtooth"; o2.type = "sawtooth"; o2.detune.value = 9; sub.type = "sine"; whine.type = "sine";
    const subG = ac.createGain(); subG.gain.value = .9;
    const whG = ac.createGain(); whG.gain.value = .0;
    // 떨림(부상 장치가 균형 잡는 느낌): 느린 사인으로 크기를 조금 흔든다
    const lfo = ac.createOscillator(), lfoG = ac.createGain(); lfo.frequency.value = 7; lfoG.gain.value = 0;
    const trem = ac.createGain(); trem.gain.value = 1;
    lfo.connect(lfoG).connect(trem.gain);
    o1.connect(f); o2.connect(f); sub.connect(subG).connect(f);
    f.connect(trem); whine.connect(whG).connect(trem);
    trem.connect(g).connect(loopBus);
    for (const o of [o1, o2, sub, whine, lfo]) o.start();
    L.hover = { g, f, o1, o2, sub, whine, whG, lfo, lfoG };
  }
  L.snow  = noiseLoop(white, "bandpass", 1500, .8);    // 눈 위를 스치는 사각거림(땅에서 빠를수록)
  L.wind  = noiseLoop(white, "bandpass", 600, .5);     // 바람(공중·활공·아주 빠를 때)
  L.rail1 = noiseLoop(white, "bandpass", 2600, 9);     // 선로 긁힘: 좁은 대역 잡음 두 개 = 쇳소리
  L.rail2 = noiseLoop(white, "bandpass", 4100, 12);
  {
    const o = ac.createOscillator(); o.type = "square"; o.frequency.value = 120;   // 자기 부상 선로의 지잉
    const f = ac.createBiquadFilter(); f.type = "bandpass"; f.frequency.value = 900; f.Q.value = 3;
    const g = ac.createGain(); g.gain.value = 0;
    o.connect(f).connect(g).connect(loopBus); o.start();
    L.railBuzz = { o, g };
  }
  // 충전: 차오를수록 높아지고 떨림이 빨라지는 음
  {
    const o = ac.createOscillator(), o2 = ac.createOscillator(); o.type = "sawtooth"; o2.type = "square";
    const f = ac.createBiquadFilter(); f.type = "lowpass"; f.frequency.value = 1500; f.Q.value = 6;
    const g = ac.createGain(); g.gain.value = 0;
    const lfo = ac.createOscillator(), lfoG = ac.createGain(), trem = ac.createGain(); lfoG.gain.value = .5; trem.gain.value = .6;
    lfo.connect(lfoG).connect(trem.gain);
    const o2g = ac.createGain(); o2g.gain.value = .35;
    o.connect(f); o2.connect(o2g).connect(f); f.connect(trem).connect(g).connect(loopBus);
    for (const v of [o, o2, lfo]) v.start();
    L.charge = { o, o2, f, g, lfo };
  }
  // 눈사태: 낮은 잡음 우르릉 + 더 낮은 울림. 가까울수록 크고 밝다
  L.aval = noiseLoop(brown, "lowpass", 200, .7);
  L.avalHi = noiseLoop(white, "lowpass", 700, .5);
}
const clamp = (v, a, b) => v < a ? a : v > b ? b : v;
function to(param, v, tc){ param.setTargetAtTime(v, Y.ac.currentTime, tc || .06); }
// s = null이면 모두 조용히. s = { vx, vy, ground, rail, glide, crouch, charge(-1 없음, 0~1), avalDist(타일 수, 없으면 null) }
Y.loops = function(s){
  if (!Y.ac || !L) return;
  if (!s){ for (const k in L) to(L[k].g.gain, 0, .08); return; }
  const sp = Math.abs(s.vx), k = clamp(sp/780, 0, 1), air = !s.ground;
  // 보드 윙윙: 땅에서는 속도 따라 높이 55→150Hz, 공중에서는 짐이 빠져 조금 높고 작게, 활공 중엔 거의 꺼짐
  const H = L.hover, base = 55 + 95*k + (air ? 18 : 0) + (s.rail ? 10 : 0);
  to(H.o1.frequency, base); to(H.o2.frequency, base); to(H.sub.frequency, base/2); to(H.whine.frequency, 520 + 900*k + (air ? 120 : 0));
  to(H.f.frequency, 260 + 1500*k + (air ? 200 : 0));
  to(H.whG.gain, .08 + .25*k);
  to(H.lfo.frequency, 5 + 10*k); to(H.lfoG.gain, air ? .25 : .1);
  to(H.g.gain, s.glide ? .012 : air ? .035 + .04*k : .04 + .09*k);
  // 눈 사각거림: 선로가 아닌 땅에서 속도에 비례, 웅크리면 조금 더 큼(보드 날을 세움)
  const snowV = (!air && !s.rail) ? clamp(sp/400, 0, 1.3)*(s.crouch ? .2 : .14) : 0;
  to(L.snow.g.gain, snowV); to(L.snow.f.frequency, 900 + 2200*k);
  // 바람: 전체 속도로, 공중·활공에서 더 크게
  const v = Math.hypot(s.vx, s.vy), kw = clamp((v - 150)/650, 0, 1);
  to(L.wind.g.gain, kw*(air ? .2 : .1) + (s.glide ? .1 : 0), .12); to(L.wind.f.frequency, 350 + 1100*kw + (s.glide ? 250 : 0), .12);
  // 선로
  const rk = s.rail ? .5 + .5*clamp(sp/480, 0, 1) : 0;
  to(L.rail1.g.gain, rk*.22, .03); to(L.rail2.g.gain, rk*.14, .03); to(L.railBuzz.g.gain, rk*.05, .03);
  to(L.rail1.f.frequency, 2200 + 900*k); to(L.railBuzz.o.frequency, 90 + 120*k);
  // 충전
  const C = L.charge;
  if (s.charge >= 0){
    const c = s.charge;
    to(C.o.frequency, 160 + 640*c, .03); to(C.o2.frequency, 320 + 1280*c, .03); to(C.f.frequency, 700 + 2600*c, .03);
    to(C.lfo.frequency, 6 + 22*c, .03); to(C.g.gain, .03 + .06*c + (c >= 1 ? .02 : 0), .02);
  } else to(C.g.gain, 0, .015);
  // 눈사태
  if (s.avalDist != null){
    const a = clamp(1 - s.avalDist/26, 0, 1), ae = a*a;
    to(L.aval.g.gain, .25 + 1.1*ae, .1); to(L.aval.f.frequency, 120 + 380*ae, .1);
    to(L.avalHi.g.gain, .02 + .22*ae, .1); to(L.avalHi.f.frequency, 400 + 1400*ae, .1);
  } else { to(L.aval.g.gain, 0, .4); to(L.avalHi.g.gain, 0, .4); }
};
window.YSFX = Y;
})();

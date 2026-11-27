# -*- coding: utf-8 -*-
"""生成可交互的听力/口语训练网页（单文件，双击即用）"""
import os, sys, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import content_listening as L
import content_reading as R
import content_speaking_part1 as P1
import content_speaking_part2 as P2
import content_speaking_final as SF
import content_keywords_simple as KS
import content_speaking_outline as O

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "index.html")

listen = []
for it in L.LISTENING:
    if it["kind"] == "dialogue":
        script = "  ".join(("M: " if s == "M" else "W: ") + t for s, t in it["lines"])
    else:
        script = it["lines"][0][1]
    listen.append(dict(id=it["id"], sec=it["section"], q=it["question"],
                       opts=it["options"], ans=it["answer"],
                       script=script, cn=it["cn"], key=it["key"]))

reading = [dict(id=r["id"], lv=r["level"], text=r["text"], zh=r["zh"],
                notes=r["notes"], tip=r["tip"]) for r in R.READING]

import content_speaking_all as SA

speaking = [dict(id=x["id"], tag=x["tag"], type=x["type"], q=x["q"], qzh=x["qzh"],
                 kw=x["kw"], anchors=x["anchors"],
                 stretch=SF.STRETCH[x["type"]], ans=x["ans"]) for x in SA.ALL]

library = [dict(id=x["id"], tag=x["tag"], type=x["type"], q=x["q"], qzh=x["qzh"],
                kw=x["kw"], ans=x["ans"]) for x in SA.ALL]

DATA = dict(listen=listen, reading=reading, speaking=speaking, library=library,
            sets=L.MOCK_SETS, sec_titles=L.SECTION_TITLES)

html = r"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>华为英语测评 · 训练台</title>
<style>
*{box-sizing:border-box;margin:0;padding:0}
:root{
  --ink:#1a1a1a; --muted:#6b6b6b; --line:#e3ded5; --paper:#faf8f4;
  --card:#fff; --accent:#b01c2e; --green:#1b6b3a; --red:#c0392b;
  --shadow:0 1px 2px rgba(26,26,26,.05),0 4px 14px rgba(26,26,26,.045);
}
body{
  font:15px/1.65 -apple-system,BlinkMacSystemFont,"Segoe UI","PingFang SC","Microsoft YaHei",sans-serif;
  color:var(--ink); background:var(--paper); -webkit-font-smoothing:antialiased;
}
header{
  position:sticky; top:0; z-index:50; background:rgba(250,248,244,.94);
  backdrop-filter:blur(12px); border-bottom:1px solid var(--line);
}
.hd-in{max-width:1000px;margin:0 auto;padding:16px 24px 0}
h1{font-size:19px;font-weight:700;letter-spacing:-.2px}
h1 em{font-style:normal;color:var(--accent)}
.sub{font-size:12.5px;color:var(--muted);margin-top:2px}
nav{display:flex;gap:4px;margin-top:14px;overflow-x:auto;scrollbar-width:none}
nav::-webkit-scrollbar{display:none}
nav button{
  border:0;background:transparent;padding:9px 15px;font:inherit;font-size:14px;
  color:var(--muted);cursor:pointer;border-bottom:2px solid transparent;
  white-space:nowrap;font-weight:500;transition:.15s;
}
nav button:hover{color:var(--ink)}
nav button.on{color:var(--accent);border-bottom-color:var(--accent);font-weight:600}
main{max-width:1000px;margin:0 auto;padding:26px 24px 90px}
section{display:none} section.on{display:block}
.intro{font-size:13.5px;color:var(--muted);margin-bottom:18px;max-width:720px}
.intro b{color:var(--ink)}
.bar{display:flex;flex-wrap:wrap;gap:8px;align-items:center;margin-bottom:18px}
.chip{
  border:1px solid var(--line);background:var(--card);border-radius:99px;
  padding:6px 14px;font:inherit;font-size:12.5px;cursor:pointer;color:var(--muted);
  transition:.15s;
}
.chip:hover{border-color:#c9c1b3;color:var(--ink)}
.chip.on{background:var(--ink);border-color:var(--ink);color:#fff}
.card{
  background:var(--card);border:1px solid var(--line);border-radius:12px;
  padding:18px 20px;margin-bottom:14px;box-shadow:var(--shadow);
}
.card.hide{display:none}
.ch{display:flex;gap:10px;align-items:baseline;margin-bottom:12px}
.tag{
  font-size:11px;font-weight:700;color:#fff;background:var(--accent);
  border-radius:5px;padding:2px 7px;letter-spacing:.3px;flex:none;
}
.tag.b{background:#2c5f8a} .tag.c{background:#7a5c1e} .tag.d{background:#4a4a4a}
.qt{font-weight:600;font-size:15px}
.opts{display:flex;flex-direction:column;gap:7px;margin-bottom:14px}
.opt{
  display:flex;gap:10px;align-items:flex-start;border:1px solid var(--line);
  border-radius:9px;padding:9px 13px;cursor:pointer;font-size:14.5px;
  transition:.12s;background:#fffdfa;
}
.opt:hover{border-color:#c9c1b3;background:#fff}
.opt .k{font-weight:700;color:var(--muted);flex:none;width:15px}
.opt.right{border-color:#8fc7a5;background:#f0f8f3}
.opt.right .k{color:var(--green)}
.opt.wrong{border-color:#e8b4ae;background:#fdf1ef}
.opt.wrong .k{color:var(--red)}
.opt .mk{margin-left:auto;font-weight:700;flex:none}
.opt.right .mk{color:var(--green)} .opt.wrong .mk{color:var(--red)}
.ctl{display:flex;gap:8px;flex-wrap:wrap}
.btn{
  border:1px solid var(--line);background:#fff;border-radius:8px;padding:7px 14px;
  font:inherit;font-size:13px;cursor:pointer;color:var(--ink);transition:.15s;
  display:inline-flex;align-items:center;gap:6px;font-weight:500;
}
.btn:hover{background:#f4f1ea;border-color:#c9c1b3}
.btn.pri{background:var(--ink);border-color:var(--ink);color:#fff}
.btn.pri:hover{background:#333}
.btn.acc{background:var(--accent);border-color:var(--accent);color:#fff}
.btn.acc:hover{filter:brightness(1.1)}
.btn:disabled{opacity:.45;cursor:default}
.ans{
  margin-top:14px;border-top:1px dashed var(--line);padding-top:13px;display:none;
  font-size:13.5px;
}
.ans.on{display:block}
.arow{display:flex;gap:8px;margin-bottom:7px;align-items:baseline}
.albl{
  flex:none;width:38px;font-size:11px;font-weight:700;color:var(--muted);
  letter-spacing:.5px;padding-top:2px;
}
.aval{flex:1}
.script{font-style:italic;color:#333;background:#f7f4ee;border-radius:7px;
  padding:9px 12px}
.keyline{font-size:12px;color:var(--green);font-weight:600}
.play{
  width:34px;height:34px;border-radius:50%;border:1px solid var(--line);
  background:#fff;cursor:pointer;display:inline-flex;align-items:center;
  justify-content:center;flex:none;transition:.15s;color:var(--ink);font-size:12px;
}
.play:hover{background:var(--ink);color:#fff;border-color:var(--ink)}
.play.on{background:var(--accent);color:#fff;border-color:var(--accent)}
h2{font-size:16px;margin:26px 0 12px;font-weight:700}
h2:first-child{margin-top:0}
h3{font-size:13px;color:var(--muted);margin:18px 0 10px;font-weight:600;
  text-transform:uppercase;letter-spacing:.8px}
.setcard{
  background:var(--card);border:1px solid var(--line);border-radius:12px;
  padding:18px 20px;margin-bottom:14px;box-shadow:var(--shadow);
}
.qlist{counter-reset:q;display:flex;flex-direction:column;gap:6px;margin:12px 0}
.qrow{
  display:flex;gap:9px;font-size:13.5px;padding:6px 0;
  border-bottom:1px dotted var(--line);
}
.qrow:last-child{border:0}
.qn{flex:none;width:20px;color:var(--muted);font-weight:700;font-size:12px;
  padding-top:2px}
.rd{background:var(--card);border:1px solid var(--line);border-radius:12px;
  padding:16px 18px;margin-bottom:12px;box-shadow:var(--shadow)}
.rdtext{font-size:16px;line-height:1.6;font-family:Georgia,"Times New Roman",serif;
  margin-bottom:4px}
.rdzh{font-size:12.5px;color:var(--muted);margin-bottom:10px}
.rnote{font-size:12.5px;color:#444;display:flex;gap:7px;margin-top:4px}
.rnote b{color:var(--accent);flex:none;font-weight:600}
.rtip{font-size:12.5px;color:var(--muted);font-style:italic;margin-top:8px;
  padding-left:2px}
.timerbox{
  background:var(--card);border:1px solid var(--line);border-radius:14px;
  padding:30px 24px;text-align:center;box-shadow:var(--shadow);
}
.clock{
  font:700 56px/1 ui-monospace,SFMono-Regular,Menlo,monospace;
  letter-spacing:-2px;color:var(--ink);margin:6px 0 4px;
}
.clock.warn{color:var(--red)}
.phase{font-size:13px;color:var(--muted);font-weight:600;letter-spacing:1px;
  text-transform:uppercase}
.qbig{font-size:19px;font-weight:600;line-height:1.5;margin:16px 0 6px;
  font-family:Georgia,serif}
.qzh{font-size:13px;color:var(--muted)}
.kw{display:flex;flex-wrap:wrap;gap:6px;justify-content:center;margin:12px 0}
.kw span{background:#f0ece3;border-radius:99px;padding:4px 12px;font-size:12.5px;
  color:#444;font-weight:500}
.essay{
  text-align:left;font-family:Georgia,serif;font-size:14.5px;line-height:1.75;
  max-width:700px;margin:16px auto 0;display:none;
}
.essay.on{display:block}
.essay p{margin-bottom:11px}
.foot{font-size:12px;color:var(--muted);margin-top:34px;padding-top:18px;
  border-top:1px solid var(--line);line-height:1.8}
.empty{font-size:13.5px;color:var(--muted);padding:20px 0}
</style>
</head>
<body>
<header><div class="hd-in">
  <h1>华为英语测评 · <em>训练台</em></h1>
  <div class="sub">听力 50 题 · 模考 3 套 · 朗读 30 句 · 口语 109 题</div>
  <nav>
    <button class="on" data-t="listen">听力特训</button>
    <button data-t="mock">模拟考试</button>
    <button data-t="read">朗读跟读</button>
    <button data-t="speak">口语计时</button>
    <button data-t="bank">示例库</button>
  </nav>
</div></header>

<main>
<section id="listen" class="on">
  <div class="intro">点选项立即判对错，点 <b>原文与解析</b> 看为什么。
  真实考试里每题只有 <b>20 秒</b> 且不可返回——练习时也请按这个节奏。</div>
  <div class="bar" id="lbar">
    <button class="chip on" data-s="all">全部 50</button>
    <button class="chip" data-s="A">A 短句转述 20</button>
    <button class="chip" data-s="B">B 对话理解 10</button>
    <button class="chip" data-s="C">C 语气判断 12</button>
    <button class="chip" data-s="D">D 逻辑句 8</button>
  </div>
  <div id="lc"></div>
</section>

<section id="mock">
  <div class="intro">按真实考试配比组卷（A 7 + B 3 + C 4 + D 1—2 = 15 题）。
  音频每题后留 <b>15 秒</b>，一次播完，中途不要暂停——练的就是“听完即选”。</div>
  <div id="mc"></div>
</section>

<section id="read">
  <div class="intro">先听示范（语速放慢 15%），再自己读一遍录音对比。
  只对比两件事：<b>重音位置</b> 和 <b>词尾 -ed / -s 的读法</b>。</div>
  <div class="bar" id="rbar">
    <button class="chip on" data-l="all">全部 30</button>
    <button class="chip" data-l="1">Level 1 基础</button>
    <button class="chip" data-l="2">Level 2 进阶</button>
    <button class="chip" data-l="3">Level 3 冲刺</button>
  </div>
  <div id="rc"></div>
</section>

<section id="speak">
  <div class="intro">60 秒准备 + 120 秒作答，与真实考试一致。点“抽题”随机出题，
  计时结束会响铃。<b>60 秒内必须出框架</b>，否则考场一定讲不完。<br>
  范文全部用简单词和短句，中等语速约 1 分 45 秒——还差十几秒时点“加长句”，插一句就够。</div>
  <div class="bar">
    <button class="btn acc" id="sdraw">抽一道题</button>
    <button class="btn" id="sstart" disabled>开始计时</button>
    <button class="btn" id="sstop" disabled>重置</button>
    <span style="flex:1"></span>
    <button class="chip on" data-ty="all">全部</button>
    <button class="chip" data-ty="A">A 观点</button>
    <button class="chip" data-ty="B">B 二选一</button>
    <button class="chip" data-ty="C">C 经历</button>
  </div>
  <div class="timerbox">
    <div class="phase" id="sphase">准备</div>
    <div class="clock" id="sclock">1:00</div>
    <div class="qbig" id="sq">点上面的按钮抽一道题</div>
    <div class="qzh" id="sqzh"></div>
    <div class="kw" id="skw"></div>
    <div style="margin-top:16px">
      <button class="btn" id="sans" style="display:none">查看范文</button>
      <button class="btn" id="sstr" style="display:none">加长句</button>
    </div>
    <div class="essay" id="sessay"></div>
    <div class="essay" id="sstretch"></div>
  </div>
</section>

<section id="bank">
  <div class="intro">109 道口语题，<b>每题都配了一篇完整示例</b>（160—225 词，中等语速约 1 分 30 秒—2 分钟）。
  编号 <b>两位数</b>是考生回忆的原题库，<b>A1／B1／C1</b> 是补充新题，<b>Q1—Q30</b> 是快速提纲题。</div>
  <div class="bar" id="bbar">
    <button class="chip on" data-b="all">全部 109</button>
    <button class="chip" data-b="A">A 观点论述 38</button>
    <button class="chip" data-b="B">B 二选一 28</button>
    <button class="chip" data-b="C">C 经历描述 43</button>
  </div>
  <div id="bc"></div>
</section>

<div class="foot">
  听力音频与朗读示范均为按真实考试题型编写的训练材料，由神经语音合成。<br>
  口语题库中的 49 道原题为考生公开回忆整理；不同年份、批次的题目会有差异，实际抽题以当次测评为准。
</div>
</main>

<script>
const D = __DATA__;

/* ---------- 导航 ---------- */
document.querySelectorAll('nav button').forEach(b=>{
  b.onclick=()=>{
    document.querySelectorAll('nav button').forEach(x=>x.classList.remove('on'));
    b.classList.add('on');
    document.querySelectorAll('section').forEach(s=>s.classList.remove('on'));
    document.getElementById(b.dataset.t).classList.add('on');
    window.scrollTo({top:0,behavior:'smooth'});
  };
});

/* ---------- 共用播放器 ---------- */
const AU = new Audio();
AU.preload='none';
let curBtn=null;
AU.onended=()=>{ if(curBtn) curBtn.classList.remove('on'); curBtn=null; };
function play(src,btn){
  if(curBtn===btn){ AU.pause(); btn.classList.remove('on'); curBtn=null; return; }
  if(curBtn) curBtn.classList.remove('on');
  AU.src=encodeURI(src); AU.play().catch(e=>{
    alert('无法播放音频：'+src+'\n请确认仓库里的 audio/listening 与 audio/reading 文件夹存在。');
  });
  btn.classList.add('on'); curBtn=btn;
}

/* ---------- 听力 ---------- */
const lc=document.getElementById('lc');
function secTag(s){
  const m={A:'',B:'b',C:'c',D:'d'};
  return '<span class="tag '+m[s]+'">'+s+'</span>';
}
D.listen.forEach(it=>{
  const el=document.createElement('article');
  el.className='card'; el.dataset.sec=it.sec;
  let oh='';
  it.opts.forEach((o,i)=>{
    oh+='<div class="opt" data-k="'+String.fromCharCode(65+i)+'">'
      +'<span class="k">'+String.fromCharCode(65+i)+'</span><span>'+o+'</span>'
      +'<span class="mk"></span></div>';
  });
  el.innerHTML=
    '<div class="ch">'+secTag(it.sec)
    +'<button class="play" title="播放">▶</button>'
    +'<span class="qt">'+it.q+'</span></div>'
    +'<div class="opts">'+oh+'</div>'
    +'<div class="ctl"><button class="btn sm">原文与解析</button></div>'
    +'<div class="ans">'
      +'<div class="arow"><span class="albl">原文</span><span class="aval"><div class="script">'+it.script+'</div></span></div>'
      +'<div class="arow"><span class="albl">解析</span><span class="aval">'+it.cn+'</span></div>'
      +'<div class="arow"><span class="albl">考点</span><span class="aval keyline">'+it.key+'</span></div>'
    +'</div>';
  lc.appendChild(el);

  el.querySelector('.play').onclick=e=>play('audio/listening/'+it.id+'.mp3',e.currentTarget);
  el.querySelectorAll('.opt').forEach(o=>{
    o.onclick=()=>{
      const k=o.dataset.k, ok=(k===it.ans);
      el.querySelectorAll('.opt').forEach(x=>{
        x.classList.remove('right','wrong');
        x.querySelector('.mk').textContent='';
      });
      o.classList.add(ok?'right':'wrong');
      o.querySelector('.mk').textContent=ok?'✓':'✕';
      if(!ok){
        const r=el.querySelector('.opt[data-k="'+it.ans+'"]');
        r.classList.add('right'); r.querySelector('.mk').textContent='✓';
      }
      el.querySelector('.ans').classList.add('on');
    };
  });
  el.querySelector('.ctl .btn').onclick=e=>{
    const a=el.querySelector('.ans');
    a.classList.toggle('on');
    e.currentTarget.textContent=a.classList.contains('on')?'收起解析':'原文与解析';
  };
});
document.querySelectorAll('#lbar .chip').forEach(c=>{
  c.onclick=()=>{
    document.querySelectorAll('#lbar .chip').forEach(x=>x.classList.remove('on'));
    c.classList.add('on');
    const s=c.dataset.s;
    document.querySelectorAll('#lc .card').forEach(el=>{
      el.classList.toggle('hide', s!=='all' && el.dataset.sec!==s);
    });
  };
});

/* ---------- 模拟考 ---------- */
const mc=document.getElementById('mc');
const byId={}; D.listen.forEach(x=>byId[x.id]=x);
Object.keys(D.sets).forEach(name=>{
  const ids=D.sets[name];
  const el=document.createElement('div'); el.className='setcard';
  let rows='';
  ids.forEach((id,i)=>{
    const o=byId[id];
    rows+='<div class="qrow"><span class="qn">'+(i+1)+'</span><span>'
      +'<b style="color:#b01c2e">'+id+'</b>　'+o.q+'</span></div>';
  });
  el.innerHTML='<div style="display:flex;align-items:center;gap:12px;flex-wrap:wrap">'
    +'<button class="play" title="播放整套">▶</button>'
    +'<b style="font-size:15px">'+name+'　<span style="font-weight:400;color:#6b6b6b;font-size:13px">15 题 · 约 6 分钟</span></b>'
    +'<span style="flex:1"></span>'
    +'<button class="btn sm key">对答案</button></div>'
    +'<div class="qlist">'+rows+'</div>'
    +'<div class="ans"></div>';
  mc.appendChild(el);
  const file='audio/listening/SET'+name.replace(/[^0-9]/g,'')+'.mp3';
  el.querySelector('.play').onclick=e=>play(file,e.currentTarget);
  el.querySelector('.key').onclick=e=>{
    const a=el.querySelector('.ans');
    if(a.classList.contains('on')){ a.classList.remove('on'); e.currentTarget.textContent='对答案'; return; }
    a.innerHTML=ids.map((id,i)=>{
      const o=byId[id];
      return '<div class="arow"><span class="albl">'+(i+1)+'.</span><span class="aval">'
        +'<b>'+o.ans+'</b>　<span style="color:#6b6b6b;font-size:12.5px">'+id+'</span>　'+o.key+'</span></div>';
    }).join('');
    a.classList.add('on'); e.currentTarget.textContent='收起答案';
  };
});

/* ---------- 朗读 ---------- */
const rc=document.getElementById('rc');
D.reading.forEach(r=>{
  const el=document.createElement('div');
  el.className='rd'; el.dataset.lv=r.lv;
  let nh='';
  r.notes.forEach(n=>{ nh+='<div class="rnote"><b>'+n[0]+'</b><span>'+n[1]+'</span></div>'; });
  el.innerHTML='<div style="display:flex;gap:10px;align-items:flex-start">'
    +'<button class="play" title="播放示范">▶</button>'
    +'<div style="flex:1">'
    +'<div class="rdtext">'+r.text+'</div>'
    +'<div class="rdzh">'+r.zh+'</div></div></div>'
    +nh+'<div class="rtip">▸ '+r.tip+'</div>';
  rc.appendChild(el);
  el.querySelector('.play').onclick=e=>play('audio/reading/'+r.id+'.mp3',e.currentTarget);
});
document.querySelectorAll('#rbar .chip').forEach(c=>{
  c.onclick=()=>{
    document.querySelectorAll('#rbar .chip').forEach(x=>x.classList.remove('on'));
    c.classList.add('on');
    const l=c.dataset.l;
    document.querySelectorAll('#rc .rd').forEach(el=>{
      el.style.display=(l==='all'||el.dataset.lv===l)?'':'none';
    });
  };
});

/* ---------- 口语计时 ---------- */
let pool=D.speaking.slice(), typeF='all', curQ=null, timer=null, phase=0;
document.querySelectorAll('#speak .chip[data-ty]').forEach(c=>{
  c.onclick=()=>{
    document.querySelectorAll('#speak .chip[data-ty]').forEach(x=>x.classList.remove('on'));
    c.classList.add('on'); typeF=c.dataset.ty;
  };
});
const sq=document.getElementById('sq'), sqzh=document.getElementById('sqzh'),
      skw=document.getElementById('skw'), sessay=document.getElementById('sessay'),
      sans=document.getElementById('sans'), sclock=document.getElementById('sclock'),
      sphase=document.getElementById('sphase'), sstart=document.getElementById('sstart'),
      sstop=document.getElementById('sstop'), sstr=document.getElementById('sstr'),
      sstretch=document.getElementById('sstretch');

document.getElementById('sdraw').onclick=()=>{
  const cand=D.speaking.filter(q=>typeF==='all'||q.type===typeF);
  curQ=cand[Math.floor(Math.random()*cand.length)];
  sq.textContent=curQ.q;
  sqzh.textContent=curQ.qzh+'　·　'+curQ.id+'　'+({A:'类型 A 观点论述',B:'类型 B 二选一',C:'类型 C 经历描述'}[curQ.type]);
  skw.innerHTML=curQ.kw.map(k=>'<span>'+k+'</span>').join('');
  skw.style.display='none';
  sessay.className='essay'; sessay.innerHTML='';
  sans.style.display='none';
  if(curQ.ans){ sans.style.display='inline-flex'; }
  sstr.style.display='none';
  sstretch.className='essay';
  sstretch.innerHTML='<div style="font-size:12.5px;color:#6b6b6b;margin-bottom:8px">'
    +'讲不满 2 分钟时，从这里挑一句插在倒数第二段之后（每句 +8—12 秒）：</div>'
    +(curQ.stretch||[]).map(t=>'<p style="margin-bottom:9px">· '+t+'</p>').join('');
  sstr.style.display='inline-flex';
  clearInterval(timer); phase=0;
  sclock.textContent='1:00'; sclock.classList.remove('warn');
  sphase.textContent='准备';
  sstart.disabled=false; sstop.disabled=true;
};

function beep(times){
  try{
    const ac=new (window.AudioContext||window.webkitAudioContext)();
    for(let i=0;i<times;i++){
      const o=ac.createOscillator(), g=ac.createGain();
      o.connect(g); g.connect(ac.destination);
      o.frequency.value=880; o.type='sine';
      const t=ac.currentTime+i*0.42;
      g.gain.setValueAtTime(0,t);
      g.gain.linearRampToValueAtTime(.28,t+.02);
      g.gain.exponentialRampToValueAtTime(.001,t+.36);
      o.start(t); o.stop(t+.4);
    }
    setTimeout(()=>ac.close(), times*450+500);
  }catch(e){}
}

function tick(sec,label,next){
  let left=sec;
  const fmt=s=>Math.floor(s/60)+':'+String(s%60).padStart(2,'0');
  sclock.textContent=fmt(left);
  sclock.classList.toggle('warn', left<=10);
  clearInterval(timer);
  timer=setInterval(()=>{
    left--;
    if(left<0){
      clearInterval(timer); beep(2);
      if(next) next(); else { sphase.textContent='时间到';
        sstart.disabled=false; sstop.disabled=false; }
      return;
    }
    sclock.textContent=fmt(left);
    sclock.classList.toggle('warn', left<=10);
    if(left===30) sphase.textContent=label+'　·　还剩 30 秒';
    if(left===10) sphase.textContent=label+'　·　还剩 10 秒';
  },1000);
}

sstart.onclick=()=>{
  if(!curQ) return;
  sstart.disabled=true; sstop.disabled=false;
  sphase.textContent='准备　·　想框架、填关键词';
  skw.style.display='flex';
  beep(1);
  tick(60,'准备',()=>{
    sphase.textContent='作答　·　开口！';
    beep(1);
    tick(120,'作答',null);
  });
};
sstop.onclick=()=>{ clearInterval(timer); phase=0;
  sclock.textContent='1:00'; sclock.classList.remove('warn');
  sphase.textContent='准备'; sstart.disabled=false; sstop.disabled=true; };
sans.onclick=()=>{
  if(!curQ.ans) return;
  if(sessay.classList.contains('on')){
    sessay.classList.remove('on'); sans.textContent='查看范文'; return;
  }
  sessay.innerHTML=curQ.ans.split('\n\n').filter(x=>x.trim())
    .map(p=>'<p>'+p.trim()+'</p>').join('');
  sessay.classList.add('on'); sans.textContent='收起范文';
  sessay.scrollIntoView({behavior:'smooth',block:'nearest'});
};

sstr.onclick=()=>{
  if(sstretch.classList.contains('on')){
    sstretch.classList.remove('on'); sstr.textContent='加长句'; return;
  }
  sstretch.classList.add('on'); sstr.textContent='收起加长句';
  sstretch.scrollIntoView({behavior:'smooth',block:'nearest'});
};

/* ---------- 示例库 ---------- */
const bc=document.getElementById('bc');
D.library.forEach(q=>{
  const el=document.createElement('div');
  el.className='rd'; el.dataset.ty=q.type;
  const body=q.ans.split('\n').filter(x=>x.trim()).map(p=>'<p style="margin-bottom:9px">'+p.trim()+'</p>').join('');
  el.innerHTML='<div class="rdtext" style="font-size:15px">'
    +'<span style="font-family:ui-monospace,monospace;font-size:12px;color:#b01c2e;font-weight:700">'
    +q.id+'</span>　'+q.q+'</div>'
    +'<div class="rdzh">'+q.qzh+'　·　'+q.tag+'</div>'
    +'<div class="kw" style="justify-content:flex-start;margin:8px 0 10px">'
    +q.kw.map(k=>'<span>'+k+'</span>').join('')+'</div>'
    +'<button class="btn sm show">看范文</button>'
    +'<div class="essay" style="margin:14px 0 0;font-size:14px">'+body+'</div>';
  bc.appendChild(el);
  const es=el.querySelector('.essay'), bt=el.querySelector('.show');
  bt.onclick=()=>{
    if(es.classList.contains('on')){ es.classList.remove('on'); bt.textContent='看范文'; return; }
    es.classList.add('on'); bt.textContent='收起范文';
  };
});
document.querySelectorAll('#bbar .chip').forEach(c=>{
  c.onclick=()=>{
    document.querySelectorAll('#bbar .chip').forEach(x=>x.classList.remove('on'));
    c.classList.add('on');
    const t=c.dataset.b;
    document.querySelectorAll('#bc .rd').forEach(el=>{
      el.style.display=(t==='all'||el.dataset.ty===t)?'':'none';
    });
  };
});
</script>
</body>
</html>
"""

html = html.replace("__DATA__", json.dumps(DATA, ensure_ascii=False, separators=(",", ":")))
open(OUT, "w", encoding="utf-8").write(html)
print("saved", OUT, round(len(html) / 1024, 1), "KB")
print("listening:", len(listen), "reading:", len(reading), "speaking:", len(speaking), "library:", len(library))

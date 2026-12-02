#!/usr/bin/env node
/* Greenbook data validator. Usage: node tools/validate.js
   Checks that every question in data/meta.js has content in its chunk, answers are in range,
   grid-in questions have answers, ids are unique and embedded images are valid PNG/WebP. */
const fs=require('fs'),path=require('path'),vm=require('vm');
const dir=path.join(__dirname,'..','data');
const ctx={};vm.createContext(ctx);
vm.runInContext(fs.readFileSync(path.join(dir,'meta.js'),'utf8')+';this.M=QB_META',ctx);
const META=ctx.M,CH={};
const sandbox={QB_CHUNK:(n,d)=>{CH[n]=d}};vm.createContext(sandbox);
const nChunks=Math.ceil(META.length/50);
for(let i=0;i<nChunks;i++){const f=path.join(dir,'c'+i+'.js');
  if(!fs.existsSync(f)){console.error('MISSING chunk file',f);continue}
  vm.runInContext(fs.readFileSync(f,'utf8'),sandbox)}
const errs=[],warn=[],seen=new Set();let imgs=0;
const isImg=s=>typeof s==='string'&&s.length>200&&/^(iVBOR|UklGR)/.test(s);
const chk=(id,s)=>{if(!isImg(s))return;imgs++;const b=Buffer.from(s,'base64');
  const ok=s.startsWith('iVBOR')?b.slice(1,4).toString()==='PNG':(b.slice(0,4).toString()==='RIFF'&&b.slice(8,12).toString()==='WEBP');
  if(!ok)errs.push(id+': corrupt embedded image')};
META.forEach((m,idx)=>{
  if(seen.has(m.id))errs.push(m.id+': duplicate id');seen.add(m.id);
  const d=(CH[Math.floor(idx/50)]||{})[m.id];
  if(!d){errs.push(m.id+': no content in chunk '+Math.floor(idx/50));return}
  if(m.t==='mc'){
    const n=(d.c||[]).length;
    if(n<2)errs.push(m.id+': fewer than 2 choices');
    if(!(m.a>=0&&m.a<n))errs.push(m.id+': answer index '+m.a+' out of range ('+n+' choices)');
  }else{
    if(!m.a||!m.a.length)warn.push(m.id+': grid-in has no accepted answer');
  }
  if(!(d.p||d.q))errs.push(m.id+': empty question text/image');
  if(!(d.e||d.r))warn.push(m.id+': no explanation');
  [d.q,d.r,...(d.c||[])].forEach(s=>chk(m.id,s));
});
console.log('questions:',META.length,'chunks:',nChunks,'images:',imgs);
console.log('errors:',errs.length,'warnings:',warn.length);
errs.slice(0,40).forEach(e=>console.log('  ERROR',e));
warn.slice(0,15).forEach(e=>console.log('  warn ',e));
process.exit(errs.length?1:0);

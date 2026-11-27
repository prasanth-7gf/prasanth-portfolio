const terrain = document.querySelector('#terrain');
let projection = 'relief';

function drawing(canvas) {
  const box = canvas.getBoundingClientRect();
  const density = Math.min(window.devicePixelRatio || 1, 2);
  canvas.width = Math.round(box.width * density);
  canvas.height = Math.round(box.height * density);
  const ctx = canvas.getContext('2d');
  ctx.scale(density, density);
  return {ctx, w: box.width, h: box.height};
}

function path(ctx, points, stroke, fill, width = 1) {
  ctx.beginPath();
  points.forEach(([x,y], index) => index ? ctx.lineTo(x,y) : ctx.moveTo(x,y));
  if (fill) { ctx.closePath(); ctx.fillStyle = fill; ctx.fill(); }
  if (stroke) { ctx.lineWidth = width; ctx.strokeStyle = stroke; ctx.stroke(); }
}

function elevation(x, y) {
  const ridge = y - .38 * Math.sin(3.6 * x + .6) + .12 * x;
  const envelope = Math.max(0, 1 - x*x) * Math.max(0, 1 - y*y);
  const summit = .6 + .25 * Math.cos(5.3*x + .5) + .12*Math.sin(8*y + 2*x);
  const folds = .09*Math.cos(19*x + 6*Math.sin(3*y)) + .055*Math.sin(24*y - 8*x);
  return envelope * (.17 + summit*Math.exp(-2.9*ridge*ridge) + folds);
}

function renderTerrain() {
  const {ctx,w,h} = drawing(terrain);
  if (!ctx || !w || !h) return;
  const scale = Math.min(w / 4.23, h / 2.75);
  const project = (x,y,z) => projection === 'relief'
    ? [w*.5 + (x*.99-y*.69)*scale, h*.57 + (x*.32+y*.56-z*1.12)*scale]
    : [w*.5+x*scale*1.5, h*.5+y*scale*.88];
  for (let k=-1; k<=1.001; k+=.25) {
    path(ctx,[project(k,-1.13,0),project(k,1.13,0)],'#979a752d');
    path(ctx,[project(-1.13,k,0),project(1.13,k,0)],'#979a752d');
  }
  if (projection === 'relief') {
    const rows = 66, cols = 80;
    for(let row=0;row<=rows;row++) {
      const y = -1 + 2*row/rows;
      const line = [];
      for(let col=0;col<=cols;col++) {
        const x=-1+2*col/cols;
        line.push(project(x,y,elevation(x,y)));
      }
      path(ctx,[...line,project(1,y,-.042),project(-1,y,-.042)],null,'#33291f');
      for(let col=0;col<cols;col++) {
        const x=-1+2*col/cols, z=elevation(x,y);
        const light=Math.min(1,Math.max(0,z+.35*(elevation(x-.04,y)-z)));
        const tone='rgb('+Math.round(165+82*light)+','+Math.round(95+74*light)+','+Math.round(52+57*light)+')';
        path(ctx,[line[col],line[col+1]],tone,null,.89);
        if (row<rows && col%4===0) {
          const next=y+2/rows;
          path(ctx,[line[col],project(x,next,elevation(x,next))],'#bb7d4d77',null,.65);
        }
      }
    }
  } else {
    // Trace horizontal slices of the same height field for the overhead view.
    const n=62;
    const samples=Array.from({length:n+1},(_,j)=>Array.from({length:n+1},(_,i)=>elevation(i*2/n-1,j*2/n-1)));
    for(let level=.035;level<1.03;level+=.041) {
      ctx.beginPath();
      for(let j=0;j<n;j++) for(let i=0;i<n;i++) {
        const corners=[[i,j],[i+1,j],[i+1,j+1],[i,j+1]];
        const cuts=[];
        for(let k=0;k<4;k++) {
          const [a,b]=corners[k], [c,d]=corners[(k+1)%4];
          const lo=samples[b][a], hi=samples[d][c];
          if ((lo>=level)===(hi>=level)) continue;
          const t=(level-lo)/(hi-lo);
          cuts.push(project((a+(c-a)*t)*2/n-1,(b+(d-b)*t)*2/n-1,0));
        }
        for(let k=0;k+1<cuts.length;k+=2) {
          ctx.moveTo(...cuts[k]);ctx.lineTo(...cuts[k+1]);
        }
      }
      ctx.strokeStyle='rgb(231,'+Math.round(126+53*level)+',83)';
      ctx.lineWidth=1.1;ctx.stroke();
    }
  }
}

function renderArt(canvas) {
  const {ctx,w,h}=drawing(canvas);
  if (!ctx || !w || !h) return;
  const kind=canvas.dataset.art;
  const palettes={platform:['#47624e','#adc6a6','#81a081','#58765b'],delivery:['#555675','#c1bfda','#a19fc0','#737494'],operations:['#8c5845','#e6b394','#ce9173','#b0765f']};
  const [outline,top,left,right]=palettes[kind];
  const scale=Math.min(w/350,h/150);
  ctx.translate(w/2,h*.52);ctx.scale(scale,scale);
  const iso=(x,y,z=0)=>[(x-y)*.93,(x+y)*.38-z];
  const gridLine=(a,b)=>path(ctx,[iso(...a),iso(...b)],outline+'25',null,.7);
  for(let i=-176;i<=176;i+=22) {
    gridLine([i,-176,-27],[i,176,-27]);gridLine([-176,i,-27],[176,i,-27]);
  }
  function box(x,y,z,a,b,depth) {
    const p=iso(x,y,z),q=iso(x+a,y,z),r=iso(x+a,y+b,z),s=iso(x,y+b,z);
    const lower=([u,v])=>[u,v+depth];
    path(ctx,[s,r,lower(r),lower(s)],outline,left);
    path(ctx,[q,r,lower(r),lower(q)],outline,right);
    path(ctx,[p,q,r,s],outline,top);
  }
  if(kind==='platform') {
    for(const z of [-19,-1,18]) box(-48,-48,z,96,96,5);
    for(let n=-38;n<42;n+=10) {
      path(ctx,[iso(n,-38,18),iso(n,38,18)],outline+'55',null,.7);
      path(ctx,[iso(-38,n,18),iso(38,n,18)],outline+'55',null,.7);
    }
    for(const [x,y] of [[-26,-25],[5,-25],[-26,7],[5,7]]) box(x,y,28,18,18,10);
  } else if(kind==='delivery') {
    for(const y of [-8,0,8]) {
      path(ctx,[[-137,y],[-103,y],[-83,y-14],[-53,y-14],[-30,y],[32,y],[54,y+15],[86,y+15],[106,y],[139,y]],outline,null,1.1);
    }
    for(const [x,y] of [[-76,-13],[0,0],[76,14]]) {
      ctx.save();ctx.translate(x,y);
      box(-17,-17,5,34,34,9);box(-11,-11,14,22,22,8);
      path(ctx,[iso(-5,0,14),iso(0,5,14),iso(6,-5,14)],outline,null,1.5);
      ctx.restore();
    }
  } else {
    for(let row=0;row<2;row++) for(let col=0;col<4;col++) {
      const x=col*29-54,y=row*29-22,levels=[1,2,3,5][col]-row;
      box(x,y,-12,22,22,4);
      for(let level=0;level<levels;level++) box(x,y,-5+level*9,22,22,6);
    }
  }
}
const panels=document.querySelectorAll('canvas');
const repaint=canvas=>canvas===terrain ? renderTerrain() : renderArt(canvas);
panels.forEach(repaint);
if ('ResizeObserver' in window) {
  const observer=new ResizeObserver(entries=>entries.forEach(entry=>repaint(entry.target)));
  panels.forEach(canvas=>observer.observe(canvas));
} else window.addEventListener('resize',()=>panels.forEach(repaint));
document.querySelectorAll('[data-view]').forEach(button=>button.addEventListener('click',()=>{
  projection=button.dataset.view;
  document.querySelectorAll('[data-view]').forEach(option=>option.setAttribute('aria-pressed',String(option===button)));
  renderTerrain();
}));

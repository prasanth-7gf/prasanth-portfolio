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

renderTerrain();
if ('ResizeObserver' in window) {
  new ResizeObserver(renderTerrain).observe(terrain);
} else window.addEventListener('resize',renderTerrain);
document.querySelectorAll('[data-view]').forEach(button=>button.addEventListener('click',()=>{
  projection=button.dataset.view;
  document.querySelectorAll('[data-view]').forEach(option=>option.setAttribute('aria-pressed',String(option===button)));
  renderTerrain();
}));

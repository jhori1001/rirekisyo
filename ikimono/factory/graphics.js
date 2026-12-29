// node graphics.js jobs.json : 各ジョブを jpeg連番→mp4 に。jobs=[{name,dur,W,H,opt,out}] (still:tなら1枚)
const pw=()=>{for(const m of ['playwright','/opt/node22/lib/node_modules/playwright'])try{return require(m)}catch(e){}throw Error('playwright が見つからない: npm install playwright')};
const {chromium}=pw(),fs=require('fs'),path=require('path'),{spawn}=require('child_process');
(async()=>{const jobs=JSON.parse(fs.readFileSync(process.argv[2])),geo=JSON.parse(fs.readFileSync(path.join(__dirname,'../assets/australia.json')));
const b=await chromium.launch({args:['--allow-file-access-from-files']});let i=0;
await Promise.all([0,1,2,3].map(async()=>{const p=await b.newPage();p.on('pageerror',e=>{console.error(e);process.exit(1)});await p.goto('file://'+path.join(__dirname,'graphics.html'));await p.evaluate(g=>ready(g),geo);
while(i<jobs.length){const j=jobs[i++];const shot=t=>p.evaluate(([j,t])=>{draw(j.name,t,j.dur,j.W,j.H,j.opt);return document.getElementById('c').toDataURL('image/jpeg',.93).slice(23)},[j,t]);
if(j.still!=null){fs.writeFileSync(j.out,Buffer.from(await shot(j.still),'base64'));continue}
const f=spawn('ffmpeg',['-y','-loglevel','error','-f','mjpeg','-r','30','-i','-','-c:v','libx264','-preset','veryfast','-crf','14','-pix_fmt','yuv420p',j.out+'.part.mp4'],{stdio:['pipe','inherit','inherit']});const done=new Promise(r=>f.on('close',r));
const n=Math.ceil(j.dur*30)+1;for(let k=0;k<n;k++){if(!f.stdin.write(Buffer.from(await shot(k/30),'base64')))await new Promise(r=>f.stdin.once('drain',r))}f.stdin.end();if(await done)process.exit(2);fs.renameSync(j.out+'.part.mp4',j.out)}}));await b.close()})();

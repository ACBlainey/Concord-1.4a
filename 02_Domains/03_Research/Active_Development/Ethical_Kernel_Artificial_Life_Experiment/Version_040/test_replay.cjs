// Optional Node smoke test of replay logic with mocked DOM/canvas (not a real browser).
const assert=require('assert'),fs=require('fs'),vm=require('vm'),path=require('path');
const script=fs.readFileSync(path.join(__dirname,'example_replay/replay.html'),'utf8').match(/<script>([\s\S]*?)<\/script>/)[1];
let callback=null;const ctx=new Proxy({}, {get:()=>()=>{},set:()=>true});const elements=new Map();
const make=()=>({textContent:'',value:'10',append(){},getContext(){return ctx}});
const get=id=>{if(!elements.has(id))elements.set(id,make());return elements.get(id)};
vm.runInNewContext(script,{document:{getElementById:get,createElement:make},setInterval(fn){callback=fn;return 1},clearInterval(){callback=null}});
assert.equal(get('pop').textContent,60);assert.equal(get('stored').textContent,0);assert.equal(get('pooled').textContent,0);assert.equal(get('protected').textContent,0);assert.equal(get('emergency').textContent,0);assert.equal(get('reciprocal').textContent,0);
get('next').onclick();assert.equal(get('tick').textContent,'Tick 5 / 300');
get('back').onclick();assert.equal(get('tick').textContent,'Tick 0 / 300');
get('play').onclick();callback();assert.equal(get('tick').textContent,'Tick 5 / 300');
get('play').onclick();assert.equal(callback,null);get('seek').value=60;get('seek').oninput();assert.equal(get('tick').textContent,'Tick 300 / 300');
get('seek').value=12;get('seek').oninput();assert.match(get('phase').textContent,/winter · resource regrowth 4.0% nominal mean per cell per tick · fixed/);
get('seek').value=31;get('seek').oninput();assert.match(get('phase').textContent,/winter · resource regrowth 8.0% nominal mean per cell per tick · fixed/);assert.ok(Number(get('protected').textContent)>=0);assert.ok(Number(get('emergency').textContent)>=0);
get('reset').onclick();assert.equal(get('tick').textContent,'Tick 0 / 300');assert.match(get('phase').textContent,/summer/);
console.log('Geographic renewal replay controls passed with mocked DOM/canvas');


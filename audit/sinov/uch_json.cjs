// js/uch/*.js va js/ovoz/*.js ni JSON ga o'qiydi: node uch_json.js <ildiz> <chiqish>
const fs=require('fs'),p=process.argv[2]+'/js/',out={};global.window=global;
for(const f of fs.readdirSync(p+'uch')){const m=f.slice(0,-3);window.F8TOP=undefined;window.F8OVOZ=undefined;window.F8OVOZI=undefined;try{(0,eval)(fs.readFileSync(p+'uch/'+f,'utf8'))}catch(e){console.log('xato',f,e.message)}if(fs.existsSync(p+'ovoz/'+f))(0,eval)(fs.readFileSync(p+'ovoz/'+f,'utf8'));out[m]={top:window.F8TOP,ovoz:window.F8OVOZ,ovozi:window.F8OVOZI}}
fs.writeFileSync(process.argv[3],JSON.stringify(out));console.log(Object.keys(out).length);

import {test} from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs';
import vm from 'node:vm';

const source=fs.readFileSync(new URL('../assets/dashboard/dashboard.js',import.meta.url),'utf8');

test('visitor dashboard makes no automatic IP or location requests', async()=>{
  const requests=[],nodes=new Map();
  let asked=0;
  function element(id){
    if(!nodes.has(id))nodes.set(id,{textContent:'',disabled:false,hidden:false,open:false,handlers:{},addEventListener(name,fn){this.handlers[name]=fn},removeAttribute(){},setAttribute(){}});
    return nodes.get(id);
  }
  element('launch-data').textContent=JSON.stringify([{name:'Test orbital launch',net:new Date(Date.now()+3600000).toISOString(),window_end:new Date(Date.now()+7200000).toISOString(),precision:'Minute',status:'Go',site:'Test launch site',url:'https://ll.thespacedevs.com/2.3.0/launches/ee7f3050-0123-4b3b-a7c7-514a9745f8fb/?format=json'}]);
  const context={document:{getElementById:element},navigator:{userAgent:'Mozilla/5.0 (Linux; Android 15)',geolocation:{getCurrentPosition(success){asked++;success({coords:{latitude:12.34567,longitude:-45.6789}})}}},fetch:async(url)=>{
    requests.push(String(url));
    if(String(url).includes('ipify'))return {ok:true,json:async()=>({ip:'192.0.2.123'})};
    return {ok:true,json:async()=>({current:{temperature_2m:20.1,weather_code:2},daily:{temperature_2m_min:[10,11],temperature_2m_max:[22,23],weather_code:[2,3]}})};
  },AbortController,URLSearchParams,Intl,Date,JSON,setTimeout,clearTimeout,setInterval:()=>0};
  vm.runInNewContext(source,context);
  assert.equal(asked,0);
  assert.equal(requests.length,0);
  assert.equal(element('visitor-os').textContent,'Android');
  assert.equal(element('launch-name').textContent,'Test orbital launch');
  assert.equal(element('launch-name').href,'https://spaceecon.com/en/launches/ee7f3050-0123-4b3b-a7c7-514a9745f8fb');
  await element('show-ip').handlers.click();
  assert.equal(requests.length,1);
  assert.equal(element('visitor-ip').textContent,'192.0.2.123');
  assert.equal(asked,0);
  element('use-location').handlers.click();
  await new Promise(resolve=>setImmediate(resolve));
  assert.equal(asked,1);
  assert.equal(requests.length,2);
  const url=new URL(requests[1]);
  assert.equal(url.searchParams.get('latitude'),'12.35');
  assert.equal(url.searchParams.get('longitude'),'-45.68');
  assert.match(element('weather-summary').textContent,/20°C.*Partly cloudy/);
  assert.match(element('weather-tomorrow').textContent,/11°C–23°C/);
});

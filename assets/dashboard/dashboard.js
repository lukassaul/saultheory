// Visitor information remains in this page; no analytics or persistence.
const byId=id=>document.getElementById(id);
function platform(){
  const ua=navigator.userAgent||'';
  if (/iPad|iPhone|iPod/.test(ua)||(/Macintosh/.test(ua)&&navigator.maxTouchPoints>1)) return 'iOS / iPadOS';
  if (/Android/.test(ua)) return 'Android';
  if (/CrOS/.test(ua)) return 'ChromeOS';
  if (/Windows/.test(ua)) return 'Windows';
  if (/Macintosh|Mac OS X/.test(ua)) return 'macOS';
  if (/Linux/.test(ua)) return 'Linux';
  return navigator.userAgentData?.platform || 'Unknown';
}
const os=byId('visitor-os');
if(os)os.textContent=platform();

async function getJSON(url){
  const controller=new AbortController();
  const timeout=setTimeout(()=>controller.abort(),12000);
  try{
    const response=await fetch(url,{signal:controller.signal,credentials:'omit',referrerPolicy:'no-referrer'});
    if(!response.ok)throw new Error('HTTP '+response.status);
    return await response.json();
  }finally{clearTimeout(timeout)}
}

const ipButton=byId('show-ip');
if(ipButton)ipButton.addEventListener('click',async()=>{
  ipButton.disabled=true;
  const target=byId('visitor-ip');
  target.textContent='Looking up…';
  try{
    const {ip}=await getJSON('https://api64.ipify.org?format=json');
    if(typeof ip!=='string'||!/^[0-9a-f:.]+$/i.test(ip))throw new Error('Invalid IP');
    target.textContent=ip;
    ipButton.hidden=true;
  }catch{target.textContent='Unavailable';ipButton.disabled=false}
});

function condition(code){
  if(code===0)return 'Clear';
  if(code===1)return 'Mostly clear';
  if(code===2)return 'Partly cloudy';
  if(code===3)return 'Cloudy';
  if([45,48].includes(code))return 'Fog';
  if([51,53,55,56,57].includes(code))return 'Drizzle';
  if([61,63,65,66,67,80,81,82].includes(code))return 'Rain';
  if([71,73,75,77,85,86].includes(code))return 'Snow';
  if([95,96,99].includes(code))return 'Thunderstorms';
  return 'Conditions unavailable';
}
const temp=n=>Number.isFinite(n)?Math.round(n)+'°C':'—';
const locationButton=byId('use-location'), weather=byId('weather-summary'), forecast=byId('weather-tomorrow'), cityForm=byId('weather-city-form'), cityResults=byId('weather-city-results');
let weatherRequest=0;
async function getWeather(lat,lon,label){
  const request=++weatherRequest;
  weather.textContent='Loading forecast…';forecast.textContent='';
  try{
    // Round browser coordinates to ~1 km, never send exact GPS coordinates.
    const params=new URLSearchParams({latitude:Number(lat).toFixed(2),longitude:Number(lon).toFixed(2),current:'temperature_2m,weather_code',daily:'temperature_2m_min,temperature_2m_max,weather_code',timezone:'auto',forecast_days:'2'});
    const result=await getJSON('https://api.open-meteo.com/v1/forecast?'+params);
    if(request!==weatherRequest)return;
    const c=result.current,d=result.daily;
    if(!c||!d)throw new Error('Incomplete forecast');
    weather.textContent=label+' · '+temp(c.temperature_2m)+' · '+condition(c.weather_code);
    forecast.textContent='Tomorrow '+temp(d.temperature_2m_min[1])+'–'+temp(d.temperature_2m_max[1])+' · '+condition(d.weather_code[1]);
  }catch{if(request===weatherRequest)weather.textContent='Weather unavailable. Try again.'}
}
if(locationButton)locationButton.addEventListener('click',()=>{
  if(!navigator.geolocation){weather.textContent='Location unavailable. Choose a city.';byId('weather-city').open=true;return}
  locationButton.disabled=true;
  weather.textContent='Waiting for location…';forecast.textContent='';
  navigator.geolocation.getCurrentPosition(async pos=>{
    await getWeather(pos.coords.latitude,pos.coords.longitude,'Near you');
    locationButton.disabled=false;
  },()=>{
    weather.textContent='Location unavailable. Choose a city.';
    byId('weather-city').open=true;
    locationButton.disabled=false;
  },{enableHighAccuracy:false,timeout:10000,maximumAge:300000});
});
if(cityForm)cityForm.addEventListener('submit',async event=>{
  event.preventDefault();
  const input=byId('weather-city-input'),value=input.value.trim();
  if(value.length<2)return;
  cityResults.replaceChildren();
  weather.textContent='Searching for city…';
  try{
    const params=new URLSearchParams({name:value,count:'5',language:'en',format:'json'});
    const {results}=await getJSON('https://geocoding-api.open-meteo.com/v1/search?'+params);
    if(!results?.length){weather.textContent='No matching city.';return}
    const select=document.createElement('select');
    select.setAttribute('aria-label','Matching cities');
    for(const result of results){
      const option=document.createElement('option');
      option.value=String(result.id);
      option.textContent=[result.name,result.admin1,result.country].filter(Boolean).join(', ');
      select.append(option);
    }
    const choose=document.createElement('button');choose.type='button';choose.textContent='Get weather';
    choose.addEventListener('click',()=>{
      const result=results.find(r=>String(r.id)===select.value);
      if(!result)return;
      byId('weather-city').open=false;
      getWeather(result.latitude,result.longitude,[result.name,result.country_code].filter(Boolean).join(', '));
    });
    cityResults.append(select,choose);
    weather.textContent='Choose a matching city.';
  }catch{weather.textContent='City search unavailable. Try again.'}
});

const launchData=byId('launch-data');
if(launchData){
  const launches=JSON.parse(launchData.textContent);
  const localTime=new Intl.DateTimeFormat(undefined,{month:'short',day:'numeric',hour:'2-digit',minute:'2-digit',timeZoneName:'short'});
  const name=byId('launch-name'),when=byId('launch-when'),site=byId('launch-site'),countdown=byId('launch-countdown');
  function updateLaunch(){
    const now=Date.now();
    const item=launches.find(x=>Date.parse(x.window_end||x.net)>now);
    if(!item){name.textContent='No upcoming window in snapshot';name.removeAttribute('href');when.textContent='Awaiting refresh';site.textContent='';countdown.textContent='';return}
    name.textContent=item.name;
    const id=item.url?.match(/^https:\/\/ll\.thespacedevs\.com\/2\.3\.0\/launches\/([0-9a-f]{8}(?:-[0-9a-f]{4}){3}-[0-9a-f]{12})\//i)?.[1];
    name.href=id?'https://spaceecon.com/en/launches/'+id:'https://www.nextspaceflight.com/launches/';
    site.textContent=item.site;
    const start=Date.parse(item.window_start||item.net),end=Date.parse(item.window_end||item.net),net=Date.parse(item.net);
    const precise=['Minute','Second','Hour'].includes(item.precision);
    if(precise){
      when.textContent='Window '+localTime.format(start)+(end>start?' – '+localTime.format(end):'');
      if(now>=start)countdown.textContent='Window open · '+item.status;
      else {
        const mins=Math.ceil((start-now)/60000),days=Math.floor(mins/1440),hours=Math.floor((mins%1440)/60);
        countdown.textContent='T− '+(days?days+'d ':'')+hours+'h '+(mins%60)+'m · '+item.status;
      }
    }else{
      when.textContent='NET '+new Intl.DateTimeFormat(undefined,{dateStyle:'medium',timeZone:'UTC'}).format(net)+' UTC · '+item.precision;
      countdown.textContent=item.status+' · time not confirmed';
    }
  }
  updateLaunch();setInterval(updateLaunch,30000);
}

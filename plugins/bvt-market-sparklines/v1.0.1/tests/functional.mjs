import { PHP } from '@php-wasm/universal';
import { loadNodeRuntime } from '@php-wasm/node';
import fs from 'node:fs';
import assert from 'node:assert/strict';
import {JSDOM} from 'jsdom';
const dir='bvt-market-sparklines/';
const seed=JSON.parse(fs.readFileSync(dir+'seed.json','utf8'));
assert.equal(Object.keys(seed).length,7);
for(const d of Object.values(seed)){
 assert.equal(d.points.length,25);
 assert.equal(d.points.at(-1)[0]-d.points[0][0],86400);
 assert(d.points.every(([t,v],i)=>Number.isFinite(v)&&v>0&&(!i||t-d.points[i-1][0]===3600)));
}
const php=new PHP(await loadNodeRuntime('8.3',{emscriptenOptions:{processId:12345}}));
php.writeFile('/plugin.php', fs.readFileSync(dir+'bvt-market-sparklines.php'));
php.writeFile('/seed.json', fs.readFileSync(dir+'seed.json'));
const result=await php.run({code:`<?php
define('ABSPATH','/');define('HOUR_IN_SECONDS',3600);
$GLOBALS['opt']=array(); $GLOBALS['events']=array(); $GLOBALS['actions']=array(); $GLOBALS['calls']=array();
function register_activation_hook($f,$cb){} function register_deactivation_hook($f,$cb){}
function add_action($a,$b,$c=10,$d=1){$GLOBALS['actions'][$a]=$b;}
function wp_next_scheduled($a,$args){return isset($GLOBALS['events'][$args[0]]);}
function wp_schedule_event($t,$r,$a,$args){$GLOBALS['events'][$args[0]]=$t;}
function wp_clear_scheduled_hook($a,$args){unset($GLOBALS['events'][$args[0]]);}
function get_option($k,$d=null){return $GLOBALS['opt'][$k]??$d;}
function update_option($k,$v,$a=false){$GLOBALS['opt'][$k]=$v;}
function add_option($k,$v,$d='',$a=''){if(isset($GLOBALS['opt'][$k]))return false;$GLOBALS['opt'][$k]=$v;return true;}
function delete_option($k){unset($GLOBALS['opt'][$k]);}
function wp_remote_get($url,$args){$GLOBALS['calls'][]=array($url,$args);return array('status'=>200,'body'=>$GLOBALS['response']);}
function is_wp_error($r){return false;}
function wp_remote_retrieve_response_code($r){return $r['status'];}
function wp_remote_retrieve_body($r){return $r['body'];}
function check($b,$msg){if(!$b)throw new Exception($msg);echo "PASS ".$msg."\\n";}
require '/plugin.php'; 
$seed=json_decode(file_get_contents('/seed.json'),true);$now=max(time(),$seed['BTC']['retrieved']);
check(count(bvt_sp_pairs())===7,'fixed whitelist');
foreach($seed as $coin=>$data)check(bvt_sp_validate($data,$now)!==null,'valid seed '.$coin);
$d=$seed['BTC'];$d['points'][12][0]+=1;check(bvt_sp_validate($d,$now)===null,'reject irregular time');
$d=$seed['BTC'];$d['points'][12][1]=-1;check(bvt_sp_validate($d,$now)===null,'reject nonpositive price');
check(bvt_sp_validate($seed['BTC'],$seed['BTC']['points'][24][0]+21601)===null,'expire >6h');
$rows=array();foreach($seed['BTC']['points'] as $p)$rows[]=array($p[0]-3600,'1','2','1',(string)$p[1]);
$rows[]=array($seed['BTC']['points'][24][0],1,2,1,999999);
$raw=array('error'=>array(),'result'=>array('XXBTZUSD'=>$rows,'last'=>0));
$parsed=bvt_sp_parse($raw,$now);check($parsed!==null && $parsed['points'][24][1]===$seed['BTC']['points'][24][1],'exclude current unclosed candle');
$raw['error']=array('failure');check(bvt_sp_parse($raw,$now)===null,'reject provider error');
bvt_sp_activate();check(count($GLOBALS['events'])===7,'activation schedules seven fixed jobs');
bvt_sp_schedule();check(count($GLOBALS['events'])===7,'no duplicate schedule');
check(count(array_unique(array_values($GLOBALS['events'])))===7,'staggered schedule');
bvt_sp_refresh('INVALID');check(count($GLOBALS['calls'])===0,'reject unknown pair');
$GLOBALS['opt']['bvt_sp_hist_BTC']['retrieved']=time()-3600;
$GLOBALS['opt']['bvt_sp_refresh_lock']=time();bvt_sp_refresh('BTC');check(count($GLOBALS['calls'])===0,'lock prevents concurrent work');
delete_option('bvt_sp_refresh_lock');
$raw['error']=array();$GLOBALS['response']=json_encode($raw);bvt_sp_refresh('BTC');
check(count($GLOBALS['calls'])===1 && strpos($GLOBALS['calls'][0][0],'pair=XBTUSD&interval=60')!==false,'one fixed Kraken request');
check(!isset($GLOBALS['opt']['bvt_sp_refresh_lock']) && $GLOBALS['opt']['bvt_sp_hist_BTC']['points'][24][1]===$seed['BTC']['points'][24][1],'successful refresh writes validated data and releases lock');
$GLOBALS['opt']['bvt_sp_hist_BTC']['retrieved']=time()-3600;
$before=$GLOBALS['opt']['bvt_sp_hist_BTC'];$raw['error']=array('failure');$GLOBALS['response']=json_encode($raw);bvt_sp_refresh('BTC');
check($before===$GLOBALS['opt']['bvt_sp_hist_BTC'] && !isset($GLOBALS['opt']['bvt_sp_refresh_lock']),'failed refresh preserves cache and releases lock');
bvt_sp_deactivate();check(count($GLOBALS['events'])===0&&!isset($GLOBALS['opt']['bvt_sp_refresh_lock']),'deactivation removes all seven jobs and lock');
echo PHP_VERSION;
`});
console.log(result.text);
assert.equal(result.exitCode,0);
const js=fs.readFileSync(dir+'sparklines.js','utf8');
const html='<body class="home"><section class="bvt-market-strip" data-endpoint="/snapshot"><div class="bvt-market-scroll">'+Object.keys(seed).map(c=>'<div data-coin="'+c+'"><strong class="bvt-market-number">123</strong></div>').join('')+'<div data-metric="hashrate"></div></div><details class="bvt-market-pei"></details></section></body>';
const dom=new JSDOM(html,{url:'https://bitcoinversus.tech/',runScripts:'outside-only',pretendToBeVisual:true});const w=dom.window;
let fetches=0;w.fetch=async(url,opts)=>{assert.equal(url,'/wp-json/bvt-sparklines/v1/history');assert.equal(opts.credentials,'same-origin');fetches++;return {ok:true,json:async()=>({period_seconds:86400,coins:seed})}};
w.eval(js);await new Promise(r=>setTimeout(r,50));
assert.equal(w.document.querySelectorAll('.bvt-sp-history svg').length,7);
assert.equal(w.document.querySelectorAll('.bvt-sp-history polyline').length,7);
assert.equal(fetches,1);
assert.equal(w.document.querySelector('[data-metric="hashrate"]').children.length,0);
assert.equal(w.document.querySelectorAll('.bvt-market-number').length,7);
assert.equal(w.document.querySelectorAll('details.bvt-market-pei').length,1);
assert.equal(w.document.querySelector('[data-coin="BTC"] polyline').getAttribute('points').split(' ').length,25);
w.document.querySelector('[data-coin="BTC"]').append(w.document.createElement('span'));await new Promise(r=>setTimeout(r,50));
assert.equal(w.document.querySelectorAll('.bvt-sp-history').length,7);assert.equal(fetches,1);
for(const box of w.document.querySelectorAll('.bvt-sp-history svg'))assert(box.getAttribute('aria-label').includes('Kraken'));
console.log('PASS DOM: seven 25-point charts, unchanged price/PEI/network, one same-origin fetch, no duplicates, accessible label');
w.close();
const unavailable=new JSDOM(html,{url:'https://bitcoinversus.tech/',runScripts:'outside-only',pretendToBeVisual:true});
unavailable.window.fetch=async()=>({ok:false});unavailable.window.eval(js);await new Promise(r=>setTimeout(r,50));
assert.equal(unavailable.window.document.querySelectorAll('.bvt-sp-history svg').length,0);
assert.equal(unavailable.window.document.querySelectorAll('.bvt-sp-history').length,7);
console.log('PASS DOM unavailable: no fabricated charts');
unavailable.window.close();
const other=new JSDOM(html.replace('class="home"','class="single"'),{url:'https://bitcoinversus.tech/story/',runScripts:'outside-only',pretendToBeVisual:true});other.window.fetch=()=>{throw Error('must not fetch');};other.window.eval(js);assert.equal(other.window.document.querySelectorAll('.bvt-sp-history').length,0);other.window.close();
console.log('PASS non-home: no charts/network requests');
const seeded=new JSDOM(html,{url:'https://bitcoinversus.tech/',runScripts:'outside-only',pretendToBeVisual:true});
seeded.window.bvtSparklineSnapshot={period_seconds:86400,coins:seed};
let seededFetch=0;seeded.window.fetch=async()=>{seededFetch++;return {ok:false};};
seeded.window.eval(js);await new Promise(r=>setTimeout(r,50));
assert.equal(seeded.window.document.querySelectorAll('.bvt-sp-history svg').length,7);assert.equal(seededFetch,0);
seeded.window.close();console.log('PASS server-preloaded cache: seven charts on first paint, no initial history request');

process.exit(0);

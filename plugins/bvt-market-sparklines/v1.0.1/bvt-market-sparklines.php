<?php
/**
 * Plugin Name: BitcoinVersus Homepage Market Sparklines
 * Description: Compact homepage-only 24-hour Kraken USD closing-price history for the existing market tiles.
 * Version: 1.0.1
 * Author: BitcoinVersus.tech
 * Requires PHP: 7.4
 */
defined('ABSPATH') || exit;

function bvt_sp_pairs() {
    return array('BTC'=>'XBTUSD','ZEC'=>'ZECUSD','DOGE'=>'XDGUSD','LTC'=>'LTCUSD','BCH'=>'BCHUSD','XMR'=>'XMRUSD','ETC'=>'ETCUSD');
}
function bvt_sp_validate($data, $now) {
    if (!is_array($data) || !isset($data['points'], $data['retrieved']) || !is_array($data['points']) || count($data['points']) !== 25 || !is_numeric($data['retrieved'])) return null;
    $last = null; $points = array();
    foreach ($data['points'] as $point) {
        if (!is_array($point) || count($point) !== 2 || !is_numeric($point[0]) || !is_numeric($point[1])) return null;
        $t = (int)$point[0]; $v = (float)$point[1];
        if ($t <= 0 || $t % 3600 !== 0 || $t > $now + 60 || !is_finite($v) || $v <= 0 || ($last !== null && $t - $last !== 3600)) return null;
        $last = $t; $points[] = array($t, $v);
    }
    if ($now - $last > 6 * HOUR_IN_SECONDS || (int)$data['retrieved'] > $now + 60) return null;
    return array('points'=>$points, 'retrieved'=>(int)$data['retrieved'], 'stale'=>($now - $last > 2 * HOUR_IN_SECONDS));
}
function bvt_sp_parse($raw, $now) {
    if (!is_array($raw) || !empty($raw['error']) || empty($raw['result']) || !is_array($raw['result'])) return null;
    $result = $raw['result']; unset($result['last']);
    if (count($result) !== 1) return null;
    $rows = reset($result);
    if (!is_array($rows) || count($rows) < 26) return null;
    $points = array();
    foreach (array_slice($rows, -26, 25) as $row) {
        if (!is_array($row) || count($row) < 5 || !is_numeric($row[0]) || !is_numeric($row[4])) return null;
        $points[] = array((int)$row[0]+HOUR_IN_SECONDS, (float)$row[4]);
    }
    return bvt_sp_validate(array('points'=>$points,'retrieved'=>$now),$now);
}
function bvt_sp_schedule() {
    $offset=30;
    foreach (array_keys(bvt_sp_pairs()) as $coin) {
        if (!wp_next_scheduled('bvt_sp_refresh_coin', array($coin))) wp_schedule_event(time()+$offset, 'hourly', 'bvt_sp_refresh_coin', array($coin));
        $offset += 45;
    }
}
function bvt_sp_activate() {
    $seed = json_decode(file_get_contents(__DIR__.'/seed.json'), true);
    if (is_array($seed)) foreach (array_keys(bvt_sp_pairs()) as $coin) {
        $data = bvt_sp_validate($seed[$coin] ?? null, time());
        $old = bvt_sp_validate(get_option('bvt_sp_hist_'.$coin, null), time());
        if ($data && (!$old || $old['points'][24][0] < $data['points'][24][0])) update_option('bvt_sp_hist_'.$coin, $data, false);
    }
    bvt_sp_schedule();
}
register_activation_hook(__FILE__, 'bvt_sp_activate');
function bvt_sp_deactivate() {
    foreach (array_keys(bvt_sp_pairs()) as $coin) wp_clear_scheduled_hook('bvt_sp_refresh_coin', array($coin));
    delete_option('bvt_sp_refresh_lock');
}
register_deactivation_hook(__FILE__, 'bvt_sp_deactivate');
function bvt_sp_refresh($coin) {
    $pairs=bvt_sp_pairs();
    if (!is_string($coin) || !isset($pairs[$coin])) return;
    $now=time(); $old=bvt_sp_validate(get_option('bvt_sp_hist_'.$coin, null),$now);
    if ($old && $now-$old['retrieved'] < 1800) return;
    $lock=(int)get_option('bvt_sp_refresh_lock',0);
    if ($lock && $now-$lock>90) delete_option('bvt_sp_refresh_lock');
    if (!add_option('bvt_sp_refresh_lock',$now,'','no')) return;
    try {
        $url='https://api.kraken.com/0/public/OHLC?pair='.rawurlencode($pairs[$coin]).'&interval=60';
        $response=wp_remote_get($url,array('timeout'=>12,'redirection'=>0,'limit_response_size'=>150000,'headers'=>array('Accept'=>'application/json')));
        if (is_wp_error($response) || (int)wp_remote_retrieve_response_code($response)!==200) return;
        $data=bvt_sp_parse(json_decode(wp_remote_retrieve_body($response),true),time());
        if ($data && (!$old || $data['points'][24][0] >= $old['points'][24][0])) update_option('bvt_sp_hist_'.$coin,$data,false);
    } finally { delete_option('bvt_sp_refresh_lock'); }
}
add_action('bvt_sp_refresh_coin','bvt_sp_refresh',10,1);
function bvt_sp_payload() {
    $now=time(); $coins=array();
    foreach (array_keys(bvt_sp_pairs()) as $coin) {
        $data=bvt_sp_validate(get_option('bvt_sp_hist_'.$coin,null),$now);
        if ($data) $coins[$coin]=$data;
    }
    return array('source'=>'Kraken spot USD hourly completed closes','period_seconds'=>86400,'server_time'=>$now,'coins'=>$coins);
}
add_action('rest_api_init',function() {
    register_rest_route('bvt-sparklines/v1','/history',array(
      'methods'=>'GET',
      'permission_callback'=>'__return_true',
      'callback'=>function() {
        $response=rest_ensure_response(bvt_sp_payload());
        $response->header('Cache-Control','public, max-age=300, must-revalidate');
        return $response;
      }
    ));
});
add_action('wp_enqueue_scripts',function() {
    if (!is_front_page()) return;
    wp_enqueue_style('bvt-market-sparklines',plugin_dir_url(__FILE__).'sparklines.css',array(),'1.0.1');
    wp_enqueue_script('bvt-market-sparklines',plugin_dir_url(__FILE__).'sparklines.js',array(),'1.0.1',true);
    wp_add_inline_script('bvt-market-sparklines','window.bvtSparklineSnapshot='.wp_json_encode(bvt_sp_payload(),JSON_HEX_TAG|JSON_HEX_AMP|JSON_HEX_APOS|JSON_HEX_QUOT).';','before');
});

/* Код приглашения или ссылка в одном поле (24.12.2026). Код ZELFIR — 6 букв и цифр, ссылка — …/?ref=КОД.
   zfCode('ZF-7K2M') → 'ZF7K2M'; zfCode('https://zelfir…/?ref=AB23CD') → 'AB23CD'; не похоже на код → ''. */
function zfCode(v){v=String(v||'').trim();if(!v)return'';
 var m=/[?&#](?:ref|invite|code)=([^&#\s]+)/i.exec(v);if(m){try{v=decodeURIComponent(m[1])}catch(e){v=m[1]}}
 else if(/[\/.]/.test(v))return'';
 v=v.toUpperCase().replace(/[\s_-]/g,'');return /^(?:[A-Z0-9]{6}|U\d{1,9})$/.test(v)?v:''}
var zfRef=zfCode((/[?&]ref=[^&#]+/i.exec(location.search)||[''])[0]);
var zfGo=function(c){if(!window.ZF_APP)return false;location.href=window.ZF_APP+'/?ref='+encodeURIComponent(c);return true};

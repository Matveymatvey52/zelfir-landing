/* Телефонная версия: код или ссылка в одном поле; по ссылке …?ref=КОД — режим «Тебя пригласили», который Максим уже нарисовал. */
(function(){
 var $=function(i){return document.getElementById(i)},f=$('w1'),inp=$('code'),ok=f.querySelector('.ok');
 function say(t,bad){ok.textContent=t;ok.classList.toggle('bad',!!bad);ok.classList.add('on')}
 f.addEventListener('submit',function(e){e.preventDefault();e.stopImmediatePropagation();var c=zfCode(inp.value);
  if(!inp.value.trim())return say('Вставь код или ссылку из приглашения.',1);
  if(!c)return say('Не похоже на код. В нём 6 букв и цифр, например ZF-7K2M. Можно вставить ссылку целиком.',1);
  if(zfGo(c))return;inp.value=c;say('Код '+c+' принят. В макете он не проверяется: на сайте здесь откроется регистрация.')},true);
 inp.addEventListener('paste',function(){setTimeout(function(){var c=zfCode(inp.value);if(c){inp.value=c;say('Взяли код из ссылки: '+c)}},0)});
 if(!zfRef)return;
 inp.value=zfRef;f.querySelector('.btn').textContent='Зарегистрироваться';
 var b=document.querySelector('.invbox');b.querySelector('.av').textContent='Z';b.querySelector('b').textContent='Тебя пригласили в ZELFIR';b.querySelector('small').textContent='Код '+zfRef+' уже на месте';
})();

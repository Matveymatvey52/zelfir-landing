/* Компьютерная версия: пришёл по ссылке …?ref=КОД — страница говорит «Тебя пригласили» и оставляет один вход. */
(function(){
 var $=function(s){return document.querySelector(s)},inp=$('#code'),ok=$('#ok1'),d1=$('#f1').closest('.door');d1.id='zfDoor1';
 function say(t,bad){ok.textContent=t;ok.classList.toggle('bad',!!bad)}
 $('#f1').onsubmit=function(e){e.preventDefault();var c=zfCode(inp.value);
  if(!inp.value.trim())return say('Вставь код или ссылку из приглашения.',1);
  if(!c)return say('Не похоже на код. В нём 6 букв и цифр, например ZF-7K2M. Можно вставить ссылку целиком.',1);
  if(zfGo(c))return;inp.value=c;say('Код '+c+' принят. В макете он не проверяется: на сайте здесь начнётся регистрация.')};
 inp.addEventListener('paste',function(){setTimeout(function(){var c=zfCode(inp.value);if(c){inp.value=c;say('Взяли код из ссылки: '+c)}},0)});
 if(!zfRef)return;
 document.body.classList.add('zf-inv');inp.value=zfRef;$('#zfTk').textContent=zfRef;
 $('.kick').lastChild.textContent='Тебя пригласили — вход открыт';
 $('#join h2').textContent='Тебя пригласили в ZELFIR';$('#join .lead').textContent='Код уже на месте. Осталось зарегистрироваться — это бесплатно.';
 d1.querySelector('h3').textContent='Приглашение уже у тебя';d1.querySelector('p').textContent='Код взяли из ссылки. Если тебя пригласил кто-то другой, впиши его код.';
 $('#f1 .btn').textContent='Зарегистрироваться';
 document.querySelectorAll('.bar .btn-mint,.dock .btn-mint').forEach(function(b){b.textContent='Принять приглашение'});
 var dk=$('.dock small');if(dk)dk.textContent='Приглашение '+zfRef;
})();

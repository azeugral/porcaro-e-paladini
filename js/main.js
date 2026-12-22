(function(){
  var d=document, root=d.documentElement;
  root.classList.add('js');

  /* nav sólida ao rolar + gaveta */
  var nav=d.querySelector('.nav'), menu=d.querySelector('.nav-menu'), gav=d.getElementById('gaveta');
  function onScroll(){nav.classList.toggle('solida',scrollY>40)}
  addEventListener('scroll',onScroll,{passive:true});onScroll();
  function fecha(){gav.hidden=true;menu.setAttribute('aria-expanded','false')}
  menu.addEventListener('click',function(){var a=gav.hidden;gav.hidden=!a;menu.setAttribute('aria-expanded',String(a));if(a)nav.classList.add('solida');else onScroll()});
  gav.addEventListener('click',function(e){if(e.target.closest('a'))fecha()});

  /* entrada do topo: hero da home (com fios) ou topo das abas */
  var hero=d.querySelector('.hero'), topoPag=d.querySelector('.topo-pag');
  var palco=d.querySelector('.hero-palco'), svg=d.querySelector('.fios'), quadro=d.querySelector('.hero-quadro');
  var pares=[['.fo1','.f1','e'],['.fo2','.f2','d'],['.fo3','.f3','e'],['.fo4','.f4','d']];
  function fios(){
    if(!svg||getComputedStyle(svg).display==='none')return;
    var P=palco.getBoundingClientRect(), Q=quadro.getBoundingClientRect();
    svg.setAttribute('viewBox','0 0 '+P.width+' '+P.height);
    pares.forEach(function(p,i){
      var f=d.querySelector(p[0]), path=svg.querySelector(p[1]);
      var r=f.getBoundingClientRect();
      var tx=new DOMMatrix(getComputedStyle(f).transform).m41||0;
      var esq=p[2]==='e';
      var x1=(esq?r.right:r.left)-tx-P.left, y1=r.top+r.height/2-P.top;
      var x2=(esq?Q.left:Q.right)-P.left+(esq?10:-10), y2=Q.top-P.top+Q.height*(i<2?.38:.62);
      var mx=(x1+x2)/2;
      path.setAttribute('d','M'+x1.toFixed(1)+' '+y1.toFixed(1)+' C'+mx.toFixed(1)+' '+y1.toFixed(1)+' '+mx.toFixed(1)+' '+y2.toFixed(1)+' '+x2.toFixed(1)+' '+y2.toFixed(1));
      path.style.setProperty('--l',Math.ceil(path.getTotalLength())+2);
    });
  }
  var alvo=hero||topoPag;
  function inicia(){fios();if(alvo)requestAnimationFrame(function(){requestAnimationFrame(function(){alvo.classList.add('pronto')})})}
  var hi=d.querySelector('.hm-pp,.pt-foto img');
  if(d.fonts&&d.fonts.ready){Promise.all([d.fonts.ready,hi&&hi.decode?hi.decode().catch(function(){}):0]).then(inicia)}else inicia();
  setTimeout(function(){if(alvo&&!alvo.classList.contains('pronto'))inicia()},1200);
  if(svg){var rt;addEventListener('resize',function(){clearTimeout(rt);rt=setTimeout(fios,80)})}

  /* entrada ao rolar, simétrica: o centro entra primeiro */
  var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('vis');io.unobserve(e.target)}})},{rootMargin:'0px 0px -8% 0px'});
  d.querySelectorAll('.sobe').forEach(function(el){
    var r=el.getBoundingClientRect(), c=Math.abs((r.left+r.width/2)-innerWidth/2)/innerWidth;
    el.style.setProperty('--d',(Math.min(c,.5)*.4).toFixed(2)+'s');io.observe(el);
  });

  /* autos: cada trecho é grifado ao passar pelo meio da tela */
  var notas={};d.querySelectorAll('.nota').forEach(function(n){notas[n.dataset.n]=n});
  var io2=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('on');var n=notas[e.target.dataset.n];if(n)n.classList.add('on');io2.unobserve(e.target)}})},{rootMargin:'-30% 0px -40% 0px'});
  d.querySelectorAll('mark.g').forEach(function(m){io2.observe(m)});

  /* lightbox das fotos */
  var lb=d.getElementById('lb'), lbi=lb.querySelector('img'), lbc=lb.querySelector('figcaption'), ultimo=null;
  d.querySelectorAll('button.ft').forEach(function(b){b.addEventListener('click',function(){
    ultimo=b;var im=b.querySelector('img');lbi.src=im.src;lbi.alt=im.alt;lbc.textContent=b.dataset.legenda||'';lb.hidden=false;d.body.style.overflow='hidden';lb.querySelector('.lb-x').focus();
  })});
  function fechaLb(){lb.hidden=true;d.body.style.overflow='';if(ultimo)ultimo.focus()}
  lb.addEventListener('click',function(e){if(e.target===lb||e.target.closest('.lb-x'))fechaLb()});
  addEventListener('keydown',function(e){if(e.key==='Escape'){if(!lb.hidden)fechaLb();if(!gav.hidden)fecha()}});

  /* formulário → WhatsApp do escritório, indicando quem cuida do assunto */
  var form=d.getElementById('form');
  if(!form)return;
  var EQ=JSON.parse(form.dataset.eq), dest=d.getElementById('destino'), ESC={nome:'Porcaro e Paladini'}; /* área sem responsável: atende o escritório */
  var q=new URLSearchParams(location.search);
  if(q.get('area')){var r0=form.querySelector('[name=area][data-a="'+q.get('area')+'"]');if(r0)r0.checked=true}
  if(q.get('p')&&EQ[q.get('p')])form.elements.quem.value=q.get('p');
  function quem(){var esc=form.elements.quem.value;if(esc)return esc;var r=form.querySelector('[name=area]:checked');return r?r.dataset.p:'marcos-paladini'}
  function atualiza(){dest.textContent=(EQ[quem()]||ESC).nome}
  form.addEventListener('change',atualiza);atualiza();
  form.addEventListener('submit',function(e){
    e.preventDefault();
    var f=form.elements, nome=f.nome.value.trim(), erro=form.querySelector('.erro');
    if(!nome){erro.hidden=false;f.nome.focus();return}
    erro.hidden=true;
    var p=EQ[quem()]||ESC, area=(form.querySelector('[name=area]:checked')||{}).value;
    var linhas=['Olá! Sou *'+nome+'* e preciso de orientação do escritório.',''];
    if(area)linhas.push('*Assunto:* '+area);
    linhas.push('*Falar com:* '+p.nome);
    if(f.cidade.value.trim())linhas.push('*Cidade/comarca:* '+f.cidade.value.trim());
    linhas.push('*Urgência:* '+f.urg.value);
    if(f.txt.value.trim())linhas.push('','*O que aconteceu:* '+f.txt.value.trim());
    linhas.push('','(mensagem enviada pelo site do Porcaro e Paladini)');
    window.open('https://wa.me/'+form.dataset.zap+'?text='+encodeURIComponent(linhas.join('\n')),'_blank','noopener');
  });
  form.elements.nome.addEventListener('input',function(){form.querySelector('.erro').hidden=true});
})();

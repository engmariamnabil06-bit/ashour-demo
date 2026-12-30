(function(){
  var rib=document.querySelector('.ribbon');
  if(rib){
    var tick=false;
    var upd=function(){
      tick=false;
      var h=document.documentElement.scrollHeight-window.innerHeight;
      var p=h>0?Math.min(1,window.scrollY/h):0;
      rib.style.transform='scaleX('+p.toFixed(4)+')';
    };
    window.addEventListener('scroll',function(){ if(!tick){tick=true;requestAnimationFrame(upd);} },{passive:true});
    upd();
  }

  var AUTO='.sec-head, .card, .libcard, .plan, .panel, .fact, .unit, .about-img, .about > div, .exam, .kpi, .board, .orn, .hero-meta';
  [].slice.call(document.querySelectorAll(AUTO)).forEach(function(el){ if(!el.classList.contains('rv')) el.classList.add('rv'); });
  var rvs=document.querySelectorAll('.rv');
  if('IntersectionObserver' in window && rvs.length){
    var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target);}});},{rootMargin:'0px 0px -6% 0px',threshold:.06});
    rvs.forEach(function(el){
      var sibs=[].slice.call(el.parentNode.children).filter(function(c){return c.classList.contains('rv');});
      var i=sibs.indexOf(el);
      el.style.transitionDelay=(Math.min(i,6)*70)+'ms';
      io.observe(el);
    });
  } else { rvs.forEach(function(el){el.classList.add('in');}); }
  setTimeout(function(){rvs.forEach(function(el){el.classList.add('in');});},1400);

  // pointer light on cards and panels (throttled to a frame)
  var hot=document.querySelectorAll('.card, .libcard, .plan, .panel');
  var raf=null, last=null;
  function apply(){
    raf=null; if(!last) return;
    var el=last.el, r=el.getBoundingClientRect();
    el.style.setProperty('--mx', ((last.x-r.left)/r.width*100)+'%');
    el.style.setProperty('--my', ((last.y-r.top)/r.height*100)+'%');
  }
  [].slice.call(hot).forEach(function(el){
    el.addEventListener('pointermove', function(ev){
      last={el:el,x:ev.clientX,y:ev.clientY};
      if(!raf) raf=requestAnimationFrame(apply);
    });
  });

  var ltitle=document.getElementById('ltitle');
  if(ltitle && window.LESSONS){
    var id=new URLSearchParams(location.search).get('id');
    var L=window.LESSONS.filter(function(x){return x.yt===id;})[0]||window.LESSONS[0];
    document.title=L.title+' · النحو أسهل';
    ltitle.textContent=L.title;
    var note=document.getElementById('lnote'); if(note) note.textContent=(L.course_title||'')+' · '+L.unit+' · '+L.dur;
    var crumbs=document.getElementById('crumbs');
    if(crumbs){
      var href=L.course==='lib'?'library.html':('course-'+L.course+'.html');
      crumbs.innerHTML='<a href="index.html">الرئيسية</a><span>·</span><a href="'+href+'">'+L.course_title+'</a><span>·</span><span>'+L.unit+'</span>';
    }
    var player=document.getElementById('player');
    if(player) player.innerHTML='<iframe src="https://www.youtube-nocookie.com/embed/'+L.yt+'?rel=0" title="'+L.title+'" allow="accelerometer;autoplay;clipboard-write;encrypted-media;gyroscope;picture-in-picture" allowfullscreen loading="lazy"></iframe>';
    var side=document.getElementById('side');
    if(side){
      var same=window.LESSONS.filter(function(x){return x.unit===L.unit;});
      if(same.length<2) same=window.LESSONS.filter(function(x){return x.course===L.course;}).slice(0,9);
      side.innerHTML=same.map(function(x){return '<a class="'+(x.yt===L.yt?'now':'')+'" href="lesson.html?id='+x.yt+'">'+x.title+'</a>';}).join('');
    }
    var BANK=[
      {k:['نحو','إعراب','الفعل','المعرب','الضمائر','اسم الفاعل','اسم المفعول','الميزان','المبالغة','الأسلوب'],
       q:'في جملة «يقرأُ الطالبُ الدرسَ» — إعراب «الدرسَ»؟',o:['مفعول به منصوب','فاعل مرفوع','خبر منصوب','اسم مجرور'],c:0,
       e:'«الدرسَ» وقع عليه فعل الفاعل، فهو مفعول به منصوب وعلامة نصبه الفتحة.'},
      {k:['نص','اللمحة','الشعري','القراءة','أغلى','الصداقة','تاريخنا'],
       q:'في عبارة «كأنّ النجومَ مصابيحُ» — الأسلوب البلاغي؟',o:['تشبيه','كناية','مجاز مرسل','استعارة مكنية'],c:0,
       e:'«كأنّ» أداة من أدوات التشبيه، فالمشبه «النجوم» والمشبه به «المصابيح» — فالأسلوب تشبيه.'},
      {k:['التعبير','الهمزة','الألف'],
       q:'الهمزة في كلمة «سُئِل» كُتبت على نبرة لأن:',o:['الهمزة مكسورة وما قبلها مضموم','الهمزة مفتوحة وما قبلها ساكن','الهمزة ساكنة وما قبلها مفتوح','الهمزة مضمومة وما قبلها مكسور'],c:0,
       e:'القاعدة: الهمزة المتوسطة تُكتب على ما يوافق أقوى الحركتين، والكسر أقوى من الضم، فتُكتب على نبرة.'},
      {k:[],q:'في جملة «العلمان مجتهدان» — إعراب «العلمان»؟',o:['مبتدأ مرفوع وعلامة رفعه الألف','مبتدأ مرفوع وعلامة رفعه الضمة','فاعل مرفوع بالواو','خبر مرفوع بالألف'],c:0,
       e:'«العلمان» مثنى، والمثنى يُرفع بالألف نيابةً عن الضمة.'}
    ];
    var txt=L.title;
    var pick=BANK.filter(function(b){return b.k.some(function(k){return txt.indexOf(k)>=0;});})[0]||BANK[3];
    var pq=document.getElementById('pq'),pquiz=document.getElementById('pquiz'),pexp=document.getElementById('pexp');
    if(pq) pq.textContent=pick.q;
    if(pquiz){
      pquiz.innerHTML=pick.o.map(function(t,i){return '<label class="opt" data-i="'+i+'"><input type="radio" name="pq"> '+t+'</label>';}).join('');
      pquiz.addEventListener('click',function(ev){
        var lab=ev.target.closest('.opt'); if(!lab) return;
        var i=+lab.getAttribute('data-i');
        pquiz.querySelectorAll('.opt').forEach(function(o,j){o.classList.remove('ok','no'); if(j===pick.c) o.classList.add('ok');});
        if(i!==pick.c) lab.classList.add('no');
        pexp.innerHTML='<strong>الإجابة:</strong> '+pick.o[pick.c]+' — '+pick.e;
        pexp.classList.add('show');
      });
    }
  }

  var gradeBtn=document.getElementById('grade');
  if(gradeBtn){
    var qs=[].slice.call(document.querySelectorAll('.q[data-correct]'));
    gradeBtn.addEventListener('click',function(){
      var score=0;
      qs.forEach(function(q){
        var correct=+q.getAttribute('data-correct');
        var chosen=q.querySelector('input:checked');
        var opts=q.querySelectorAll('.opt');
        opts.forEach(function(o,j){o.classList.remove('ok','no'); if(j===correct) o.classList.add('ok');});
        if(chosen){var ci=+chosen.closest('.opt').getAttribute('data-i'); if(ci===correct) score++; else chosen.closest('.opt').classList.add('no');}
        q.querySelector('.exp').classList.add('show');
      });
      document.getElementById('score').textContent=score;
      gradeBtn.textContent='صحّح تاني';
    });
    var clock=document.getElementById('clock'),left=600;
    setInterval(function(){ if(left<=0)return; left--; var m=Math.floor(left/60),s=left%60; clock.textContent=(m<10?'0':'')+m+':'+(s<10?'0':'')+s; },1000);
  }
})();

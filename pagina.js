/* Site MBA: links de WhatsApp, redes, contadores, revelar ao rolar e teste de 3 perguntas. Sem biblioteca. */
(function () {
  var C = window.MBA || {};
  var reduz = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  /* ---------- WhatsApp: toda chamada cai no Lion Chat com a origem marcada ---------- */
  function linkWpp(origem, extra) {
    var txt = C.mensagemPadrao + (extra ? "\n\n" + extra : "") + "\n\n(origem: site/" + origem + ")";
    return "https://wa.me/" + C.whatsapp + "?text=" + encodeURIComponent(txt);
  }
  document.querySelectorAll("[data-wpp]").forEach(function (a) {
    a.href = linkWpp(a.getAttribute("data-wpp"));
    a.target = "_blank";
    a.rel = "noopener";
  });

  /* ---------- redes e contatos vindos do config.js ---------- */
  document.querySelectorAll("[data-rede]").forEach(function (a) {
    var url = (C.redes || {})[a.getAttribute("data-rede")];
    if (url) a.href = url; else a.remove();
  });
  document.querySelectorAll("[data-campo]").forEach(function (el) {
    var v = C[el.getAttribute("data-campo")];
    if (v) el.textContent = v;
  });
  var mail = document.querySelector("[data-campo-mail]");
  if (mail && C.email) mail.href = "mailto:" + C.email;
  var ano = document.getElementById("ano");
  if (ano) ano.textContent = new Date().getFullYear();

  /* ---------- título palavra a palavra ---------- */
  var h1 = document.querySelector(".titulo-palavras");
  if (h1 && !reduz) {
    var i = 0;
    (function quebra(no) {
      Array.prototype.slice.call(no.childNodes).forEach(function (n) {
        if (n.nodeType === 3) {
          var frag = document.createDocumentFragment();
          n.textContent.split(/(\s+)/).forEach(function (w) {
            if (!w) return;
            if (/^\s+$/.test(w)) { frag.appendChild(document.createTextNode(w)); return; }
            var s = document.createElement("span");
            s.className = "p"; s.textContent = w;
            s.style.animationDelay = (0.15 + i++ * 0.07) + "s";
            frag.appendChild(s);
          });
          n.parentNode.replaceChild(frag, n);
        } else if (n.nodeType === 1) {
          n.classList.add("p");
          n.style.animationDelay = (0.15 + i++ * 0.07) + "s";
        }
      });
    })(h1);
  }

  /* ---------- contadores em R$ ---------- */
  function formata(v, inteiro) {
    return inteiro ? String(Math.round(v)) : v.toLocaleString("pt-BR", { minimumFractionDigits: 2, maximumFractionDigits: 2 });
  }
  function conta(el) {
    if (el._contou) return; el._contou = true;
    var alvo = parseFloat(el.getAttribute("data-conta")), inteiro = el.hasAttribute("data-int");
    if (reduz) { el.textContent = formata(alvo, inteiro); return; }
    var t0 = null, dur = 1600;
    function passo(t) {
      if (!t0) t0 = t;
      var p = Math.min((t - t0) / dur, 1), e = 1 - Math.pow(1 - p, 3);
      el.textContent = formata(alvo * e, inteiro);
      if (p < 1) requestAnimationFrame(passo);
    }
    requestAnimationFrame(passo);
  }

  /* ---------- grade de 60 parcelas (5 anos) ---------- */
  var grade = document.getElementById("grade");
  if (grade) {
    for (var k = 0; k < 60; k++) {
      var c = document.createElement("i");
      c.style.transitionDelay = (0.3 + k * 0.025) + "s";
      grade.appendChild(c);
    }
  }
  document.querySelectorAll(".sequelas-grade span").forEach(function (s, n) {
    s.style.transitionDelay = (n * 0.05) + "s";
  });

  /* ---------- revelar ao rolar ---------- */
  var obs = new IntersectionObserver(function (es) {
    es.forEach(function (e) {
      if (!e.isIntersecting) return;
      e.target.classList.add("visto");
      e.target.querySelectorAll("[data-conta]").forEach(conta);
      obs.unobserve(e.target);
    });
  }, { threshold: 0.18, rootMargin: "0px 0px -6% 0px" });
  document.querySelectorAll(".revela").forEach(function (el, n) {
    var irmaos = el.parentNode.querySelectorAll(":scope > .revela");
    var idx = Array.prototype.indexOf.call(irmaos, el);
    if (idx > 0) el.style.transitionDelay = Math.min(idx * 0.12, 0.5) + "s";
    obs.observe(el);
  });
  document.querySelectorAll(".hero [data-conta]").forEach(function (el) { setTimeout(function () { conta(el); }, 900); });

  /* ---------- topo, barra de progresso, menu ativo, botão flutuante ---------- */
  var topo = document.getElementById("topo"), barra = document.querySelector(".progresso");
  var flutua = document.querySelector(".flutua"), hero = document.getElementById("inicio");
  var links = document.querySelectorAll(".menu a"), pedindo = false;
  function aoRolar() {
    pedindo = false;
    var y = window.scrollY, h = document.documentElement.scrollHeight - innerHeight;
    topo.classList.toggle("rolou", y > 20);
    barra.style.transform = "scaleX(" + (h > 0 ? y / h : 0) + ")";
    if (flutua) flutua.classList.toggle("mostra", y > (hero ? hero.offsetHeight * 0.7 : 500));
    var meio = y + innerHeight * 0.45;
    links.forEach(function (a) {
      var href = a.getAttribute("href");
      if (href.charAt(0) !== "#") return; /* nas páginas-resposta o menu aponta para a home */
      var s = document.querySelector(href);
      a.classList.toggle("ativo", s && s.offsetTop <= meio && s.offsetTop + s.offsetHeight > meio);
    });
  }
  addEventListener("scroll", function () { if (!pedindo) { pedindo = true; requestAnimationFrame(aoRolar); } }, { passive: true });
  aoRolar();

  /* pausa a faixa corrida fora da tela */
  var trilho = document.querySelector(".faixa-trilho");
  if (trilho) new IntersectionObserver(function (es) {
    trilho.style.animationPlayState = es[0].isIntersecting ? "running" : "paused";
  }).observe(trilho);

  /* ---------- teste de 3 perguntas ---------- */
  var quiz = document.getElementById("quiz");
  if (quiz) {
    var resp = [], fora = false, passos = quiz.querySelectorAll(".quiz-passo");
    var bq = document.getElementById("quizBarra");
    var perguntas = ["Carteira assinada na época", "Sequela", "Quando foi"];
    function vai(n) {
      passos.forEach(function (p) { p.classList.toggle("ativo", +p.getAttribute("data-passo") === n); });
      bq.style.transform = "scaleX(" + Math.max(0.05, (n - 1) / 3) + ")";
    }
    quiz.querySelectorAll("fieldset button").forEach(function (b) {
      b.addEventListener("click", function () {
        var n = +b.closest("fieldset").getAttribute("data-passo");
        resp[n - 1] = b.getAttribute("data-r");
        if (n === 1) fora = b.hasAttribute("data-fora");
        if (n < 3) { vai(n + 1); return; }
        var t = document.getElementById("quizTitulo"), x = document.getElementById("quizTexto");
        if (fora) {
          t.textContent = "Vale conferir com a equipe";
          x.textContent = "Em regra, o auxílio-acidente é para quem tinha carteira assinada, era doméstico, avulso ou trabalhava na roça. Mesmo assim, há detalhes, como o período logo depois de sair de um emprego. Mande a sua situação para a equipe conferir.";
        } else {
          t.textContent = "Seu caso merece uma análise";
          x.textContent = "Pelas suas respostas, vale a pena a equipe da Dra. Aline olhar os seus documentos. Mande agora e a conversa começa com as suas respostas.";
        }
        var resumo = "Minhas respostas no teste do site:\n" + perguntas.map(function (q, j) { return "• " + q + ": " + resp[j]; }).join("\n");
        document.getElementById("quizWpp").href = linkWpp("teste", resumo);
        vai(4);
      });
    });
    document.getElementById("quizRefazer").addEventListener("click", function () { resp = []; fora = false; vai(1); });
  }
})();

// BoostLab: mobile menu, header border, hero entrance, consent mode, lead tracking.
(function () {
  var d = document, root = d.documentElement;
  root.classList.remove('no-js');
  root.classList.add('js');
  requestAnimationFrame(function () { requestAnimationFrame(function () { root.classList.add('ready'); }); });

  var hdr = d.querySelector('.hdr');
  var onScroll = function () { hdr && hdr.classList.toggle('scrolled', scrollY > 8); };
  addEventListener('scroll', onScroll, { passive: true }); onScroll();

  var burger = d.querySelector('.burger');
  var closeNav = function () { root.classList.remove('nav-open'); burger && burger.setAttribute('aria-expanded', 'false'); };
  burger && burger.addEventListener('click', function () {
    var open = root.classList.toggle('nav-open');
    burger.setAttribute('aria-expanded', open ? 'true' : 'false');
  });
  d.querySelectorAll('.drawer a').forEach(function (a) { a.addEventListener('click', closeNav); });
  addEventListener('keydown', function (e) { if (e.key === 'Escape') closeNav(); });

  // consent (Consent Mode v2; Meta pixel only after opt-in)
  var ck = d.querySelector('.ck'), KEY = 'bl_consent';
  function getC() { try { return localStorage.getItem(KEY); } catch (e) { return null; } }
  function setC(v) { try { localStorage.setItem(KEY, v); } catch (e) {} }
  function grant() {
    if (window.gtag) gtag('consent', 'update', { ad_storage: 'granted', analytics_storage: 'granted', ad_user_data: 'granted', ad_personalization: 'granted' });
    if (window.BL_PIXEL && !window.fbq) {
      !function (f, b, e, v, n, t, s) { if (f.fbq) return; n = f.fbq = function () { n.callMethod ? n.callMethod.apply(n, arguments) : n.queue.push(arguments); }; if (!f._fbq) f._fbq = n; n.push = n; n.loaded = !0; n.version = '2.0'; n.queue = []; t = b.createElement(e); t.async = !0; t.src = v; s = b.getElementsByTagName(e)[0]; s.parentNode.insertBefore(t, s); }(window, d, 'script', 'https://connect.facebook.net/en_US/fbevents.js');
      fbq('init', window.BL_PIXEL); fbq('track', 'PageView');
    }
  }
  var c = getC();
  if (c === 'yes') grant();
  else if (!c && ck) setTimeout(function () { ck.classList.add('show'); }, 1500);
  if (ck) {
    ck.querySelector('.ok').addEventListener('click', function () { setC('yes'); grant(); ck.classList.remove('show'); });
    ck.querySelector('.no').addEventListener('click', function () { setC('no'); ck.classList.remove('show'); });
  }

  // a sent form is the lead; clicks on email/phone are only a weaker signal
  function track(ev, m) {
    if (!window.gtag) return;
    gtag('event', ev, { method: m });
    var lbl = (window.BL_ADS || {})[m];
    if (lbl) gtag('event', 'conversion', { send_to: lbl });
  }
  d.querySelectorAll('a[href^="mailto:"],a[href^="tel:"]').forEach(function (a) {
    a.addEventListener('click', function () { track('contact_click', a.href.split(':')[0] === 'tel' ? 'phone' : 'email'); });
  });

  var form = d.querySelector('.lf');
  if (!form) return;
  var f = form.elements, btn = form.querySelector('button'), msg = form.querySelector('.lf-msg'), label = btn.textContent;
  d.querySelectorAll('[data-lead="mockup"]').forEach(function (a) {
    a.addEventListener('click', function () { if (!f.message.value) f.message.value = form.dataset.mockup + ': '; });
  });
  form.addEventListener('submit', function (e) {
    e.preventDefault();
    if (btn.disabled) return;
    var v = f.contact.value.trim();
    if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(v) && v.replace(/\D/g, '').length < 6) {
      msg.textContent = form.dataset.bad; f.contact.focus(); return;
    }
    function done() { var ok = d.querySelector('.lf-ok'); form.hidden = true; ok.hidden = false; ok.focus(); }
    if (f._honey.value) return done(); // honeypot: a bot filled the hidden field
    btn.disabled = true; btn.textContent = form.dataset.busy; msg.textContent = '';
    var q = new URLSearchParams(location.search), src = ['utm_source', 'utm_medium', 'utm_campaign'].map(function (k) { return q.get(k); }).filter(Boolean).join(' / ');
    var stop = new AbortController(), timer = setTimeout(function () { stop.abort(); }, 15000);
    fetch(form.action.replace('.co/', '.co/ajax/'), {
      method: 'POST', headers: { 'Content-Type': 'application/json', Accept: 'application/json' }, signal: stop.signal,
      body: JSON.stringify({
        _subject: 'BoostLab: ' + f.name.value.trim(), _template: 'table', _replyto: v.indexOf('@') > 0 ? v : undefined,
        name: f.name.value, contact: v, message: f.message.value || '-',
        language: root.lang, page: location.pathname, source: src || (q.has('gclid') ? 'Google Ads' : d.referrer) || '-'
      })
    }).then(function (r) { return r.json(); }).then(function (r) {
      if (String(r.success) !== 'true') throw r;
      track('generate_lead', 'form'); if (window.fbq) fbq('track', 'Lead');
      done();
    }).catch(function () {
      // not delivered: the address in the error text opens a ready email with the same request
      var mail = 'info@boostlab.lt', p = form.dataset.err.split(mail), a = d.createElement('a');
      a.textContent = mail;
      a.href = 'mailto:' + mail + '?subject=BoostLab&body=' + encodeURIComponent(f.name.value + '\n' + v + '\n\n' + f.message.value);
      msg.textContent = p[0]; msg.appendChild(a); msg.append(p.slice(1).join(mail));
      btn.disabled = false; btn.textContent = label;
    }).then(function () { clearTimeout(timer); });
  });
})();

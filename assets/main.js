(() => {
  'use strict';
  const $ = (s, root = document) => root.querySelector(s);

  // Mobile menu
  const menu = $('.menu'), nav = $('#nav');
  const setMenu = open => { nav.classList.toggle('open', open); menu.setAttribute('aria-expanded', open); };
  menu.addEventListener('click', () => setMenu(!nav.classList.contains('open')));
  document.addEventListener('keydown', e => { if (e.key === 'Escape' && nav.classList.contains('open')) { setMenu(false); menu.focus(); } });

  // Scroll reveal
  const items = document.querySelectorAll('.reveal');
  if ('IntersectionObserver' in window) {
    const io = new IntersectionObserver(entries => entries.forEach(en => {
      if (en.isIntersecting) { en.target.classList.add('in'); io.unobserve(en.target); }
    }), { threshold: 0.08 });
    items.forEach(el => io.observe(el));
  } else items.forEach(el => el.classList.add('in'));

  // Enquiry form
  const form = $('#enquiry');
  if (!form) return;
  const ENDPOINT = 'https://formsubmit.co/ajax/sparkainfotech@gmail.com';
  const WHATSAPP = 'https://wa.me/918007607797?text=';
  const status = $('#status'), button = $('button[type=submit]', form);
  const loadedAt = Date.now();
  form.noValidate = true; // use our own messages; native checks still apply without JavaScript

  // Preselect a product from links such as Contact.html?interest=hotel
  const wanted = new URLSearchParams(location.search).get('interest');
  const option = wanted && Array.from(form.interest.options).find(o => o.dataset.key === wanted);
  if (option) form.interest.value = option.value;

  const rules = {
    name: v => v.length >= 2 ? '' : 'Please enter your name.',
    email: v => /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(v) ? '' : 'Please enter a valid email address.',
    phone: v => !v || (/^\+?[\d\s()-]+$/.test(v) && v.replace(/\D/g, '').length >= 7 && v.replace(/\D/g, '').length <= 15) ? '' : 'Please enter a valid phone number, or leave it empty.',
    interest: v => v ? '' : 'Please choose what you are interested in.',
    message: v => v.length >= 10 ? '' : 'Please tell us a little more (at least 10 characters).'
  };
  const check = field => {
    const message = rules[field](form.elements[field].value.trim());
    form.elements[field].setAttribute('aria-invalid', !!message);
    $('#' + field + '-err').textContent = message;
    return !message;
  };
  Object.keys(rules).forEach(f => form.elements[f].addEventListener('input', () => {
    if (form.elements[f].getAttribute('aria-invalid') === 'true') check(f);
  }));

  const enquiryText = () => `Hello SPARKA INFOTECH,\nName: ${form.elements.name.value.trim()}\nInterested in: ${form.interest.value}\n${form.message.value.trim()}`;
  const show = (ok, text, withWhatsApp) => {
    status.className = 'status ' + (ok ? 'ok' : 'bad');
    status.textContent = text;
    if (withWhatsApp) {
      const a = document.createElement('a');
      a.href = WHATSAPP + encodeURIComponent(enquiryText());
      a.target = '_blank'; a.rel = 'noopener';
      a.textContent = ' Send it on WhatsApp instead.';
      status.append(a);
    }
  };

  $('#send-wa').addEventListener('click', () => {
    const valid = ['name', 'interest', 'message'].map(check).every(Boolean);
    if (valid) window.open(WHATSAPP + encodeURIComponent(enquiryText()), '_blank', 'noopener');
  });

  form.addEventListener('submit', async e => {
    e.preventDefault();
    status.className = 'status';
    const results = Object.keys(rules).map(check);
    if (!results.every(Boolean)) { $('[aria-invalid=true]', form).focus(); return; }
    // Spam checks: hidden honeypot field, and forms filled implausibly fast
    if (form._honey.value) return;
    if (Date.now() - loadedAt < 3000) { show(false, 'That was very quick. Please wait a moment and press send again.'); return; }

    button.disabled = true; button.textContent = 'Sending…';
    const abort = new AbortController();
    const timer = setTimeout(() => abort.abort(), 15000);
    try {
      const data = Object.fromEntries(new FormData(form));
      data._subject = 'Website enquiry: ' + form.interest.value;
      data._template = 'table';
      const res = await fetch(ENDPOINT, {
        method: 'POST', signal: abort.signal,
        headers: { 'Content-Type': 'application/json', Accept: 'application/json' },
        body: JSON.stringify(data)
      });
      const reply = await res.json();
      // FormSubmit returns success as a string; an unactivated form returns "false"
      if (!res.ok || String(reply.success) !== 'true') throw new Error(reply.message || 'Rejected');
      show(true, 'Thank you. Your enquiry has been sent.');
      form.reset();
    } catch (err) {
      console.warn('Enquiry not sent:', err.message);
      show(false, 'Sorry, your enquiry could not be sent. Please email sparkainfotech@gmail.com or try again.', true);
    } finally {
      clearTimeout(timer);
      button.disabled = false; button.textContent = 'Send enquiry';
    }
  });
})();

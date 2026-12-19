'use strict';
(() => {
  document.querySelectorAll('[data-cs-gallery]').forEach(gallery => {
    const frames = [...gallery.querySelectorAll('.frame')];
    const thumbs = [...document.querySelectorAll('[data-cs-slide]')];
    let current = 0;
    const show = next => {
      if (!frames.length) return;
      current = (next + frames.length) % frames.length;
      frames.forEach((frame, i) => { frame.hidden = i !== current; });
      thumbs.forEach((thumb, i) => thumb.setAttribute('aria-pressed', String(i === current)));
    };
    thumbs.forEach((thumb, i) => thumb.addEventListener('click', () => show(i)));
    gallery.querySelectorAll('[data-cs-step]').forEach(button => button.addEventListener('click', () => show(current + Number(button.dataset.csStep))));
  });
  document.querySelectorAll('[data-cs-product-form]').forEach(form => {
    const data = form.querySelector('[data-cs-variants]');
    const idInput = form.querySelector('[data-cs-variant-id]');
    const status = form.querySelector('[data-cs-variant-status]');
    const selects = [...form.querySelectorAll('[data-cs-option]')];
    if (!data || !idInput || !selects.length) return;
    let variants = [];
    try { variants = JSON.parse(data.textContent); } catch { status.textContent = 'Options are being updated.'; return; }
    const sync = () => {
      const chosen = selects.map(select => select.value);
      const match = variants.find(variant => variant.options.every((value, i) => value === chosen[i]));
      if (match) {
        idInput.value = match.id;
        status.textContent = 'Selected: ' + match.title;
      } else {
        status.textContent = 'This combination is not available.';
      }
    };
    selects.forEach(select => select.addEventListener('change', sync));
    sync();
  });
})();

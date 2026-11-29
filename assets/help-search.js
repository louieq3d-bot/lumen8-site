/* Help-centre search: filters the guide index (.help-list items) as you type. No index file, no network. */
(function () {
  var box = document.querySelector('.help-search');
  if (!box) return;
  var lists = Array.prototype.slice.call(document.querySelectorAll('.help-list'));
  var input = document.createElement('input');
  input.type = 'search';
  input.placeholder = box.getAttribute('data-placeholder') || 'Search help';
  input.setAttribute('aria-label', input.placeholder);
  input.style.cssText = 'width:100%;max-width:32rem;padding:.6rem .8rem;margin:0 0 1rem;font:inherit;border:1px solid currentColor;border-radius:.5rem;background:transparent;color:inherit';
  var none = document.createElement('p');
  none.textContent = box.getAttribute('data-none') || 'No matching pages';
  none.hidden = true;
  box.appendChild(input); box.appendChild(none);
  var norm = function (s) { return (s || '').toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, ''); };
  var rows = [];
  lists.forEach(function (ul) {
    Array.prototype.slice.call(ul.children).forEach(function (li) { rows.push({ li: li, ul: ul, t: norm(li.textContent) }); });
  });
  input.addEventListener('input', function () {
    var words = norm(input.value).split(/\s+/).filter(Boolean), shown = 0;
    rows.forEach(function (r) {
      var ok = words.every(function (w) { return r.t.indexOf(w) >= 0; });
      r.li.hidden = !ok; if (ok) shown++;
    });
    lists.forEach(function (ul) {
      var any = Array.prototype.some.call(ul.children, function (li) { return !li.hidden; });
      ul.hidden = !any;
      var h = ul.previousElementSibling;
      if (h && /^H[2-4]$/.test(h.tagName)) h.hidden = !any;
    });
    none.hidden = shown > 0;
  });
})();

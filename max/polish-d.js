/* Прокачка компьютерной версии (09.12.2026): живые фото в кружках ролей на первом экране.
   Кружки рисует скрипт Максима и перерисовывает при каждом выборе роли, поэтому фото вставляются заново после каждой перерисовки.
   Цвет роли остаётся кольцом вокруг фото, значок роли — в цветном кружке сбоку. */
(function () {
  var NS = 'http://www.w3.org/2000/svg';
  var PH = { client: 'img/role-client.webp', pro: 'img/role-pro.webp', partner: 'img/role-partner.webp' };
  function el(t, a) { var e = document.createElementNS(NS, t); for (var k in a) e.setAttribute(k, a[k]); return e; }
  function apply() {
    var nodes = document.getElementById('nodes'); if (!nodes) return;
    var svg = nodes.ownerSVGElement, defs = svg && svg.querySelector('defs'); if (!defs) return;
    nodes.querySelectorAll('g.node').forEach(function (g) {
      if (g.querySelector('.zf-ph')) return;
      var c = g.querySelector('circle.body'), k = g.getAttribute('data-role'); if (!c || !PH[k]) return;
      var cx = +c.getAttribute('cx'), cy = +c.getAttribute('cy'), r = +c.getAttribute('r'), col = c.getAttribute('fill'), op = c.getAttribute('opacity') || '1';
      var id = 'zfc-' + k + '-' + r;
      if (!document.getElementById(id)) { var cp = el('clipPath', { id: id }); cp.appendChild(el('circle', { cx: cx, cy: cy, r: r - 3.5 })); defs.appendChild(cp); }
      var im = el('image', { href: PH[k], x: cx - r, y: cy - r, width: 2 * r, height: 2 * r, preserveAspectRatio: 'xMidYMid slice', 'clip-path': 'url(#' + id + ')', 'class': 'zf-ph', opacity: op });
      im.setAttributeNS('http://www.w3.org/1999/xlink', 'xlink:href', PH[k]);
      c.parentNode.insertBefore(im, c.nextSibling);
      var ic = im.nextElementSibling;
      if (ic && ic.tagName.toLowerCase() === 'g') {
        var bx = cx + r * 0.72, by = cy + r * 0.72;
        g.insertBefore(el('circle', { cx: bx, cy: by, r: 15, fill: col, 'class': 'zf-badge', opacity: op }), ic);
        ic.setAttribute('transform', 'translate(' + bx + ' ' + by + ') scale(.62)');
      }
    });
  }
  var n = document.getElementById('nodes');
  if (n) { new MutationObserver(apply).observe(n, { childList: true }); apply(); }
})();

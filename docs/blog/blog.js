// Shared by /bom/ and /bom/blog/: reads posts.md and renders it. No build step.
(function () {
  const esc = s => s.replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
  function inline(s) {
    s = esc(s);
    s = s.replace(/`([^`]+)`/g, '<code>$1</code>');
    s = s.replace(/&quot;([^&]*?)&quot;/g, '“$1”'); // published text uses curly double quotes (STYLE.md)
    s = s.replace(/\[([^\]]+)\]\(([^)\s]+)\)/g, (m, t, u) => /^(https?:|\.\.?\/|\/|#)/.test(u) ? `<a href="${u}">${t}</a>` : t);
    s = s.replace(/\*\*([^*]+)\*\*/g, '<strong>$1</strong>');
    s = s.replace(/(^|[^*])\*([^*\s][^*]*)\*/g, '$1<em>$2</em>');
    return s;
  }
  function block(md) {
    const out = [], lines = md.split('\n');
    let para = [], list = null, quote = [];
    const flush = () => {
      if (para.length) { out.push('<p>' + inline(para.join(' ')) + '</p>'); para = []; }
      if (list) { out.push('<ul>' + list.map(li => '<li>' + inline(li) + '</li>').join('') + '</ul>'); list = null; }
      if (quote.length) { out.push('<blockquote>' + inline(quote.join(' ')) + '</blockquote>'); quote = []; }
    };
    for (const raw of lines) {
      const l = raw.trimEnd();
      if (!l.trim()) { flush(); continue; }
      let m;
      if ((m = l.match(/^###\s+(.*)/))) { flush(); out.push('<h4>' + inline(m[1]) + '</h4>'); }
      else if ((m = l.match(/^\s*[-*]\s+(.*)/))) { if (para.length || quote.length) flush(); (list = list || []).push(m[1]); }
      else if ((m = l.match(/^>\s?(.*)/))) { if (para.length || list) flush(); quote.push(m[1]); }
      else if (list && /^\s{2,}/.test(raw)) { list[list.length - 1] += ' ' + l.trim(); }
      else { if (list || quote.length) flush(); para.push(l.trim()); }
    }
    flush();
    return out.join('');
  }
  const slug = (d, t) => d + '-' + t.toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '').slice(0, 60);
  function parse(md) {
    md = md.replace(/<!--[\s\S]*?-->/g, '');
    const parts = md.split(/^## /m).slice(1), posts = [];
    for (const p of parts) {
      const nl = p.indexOf('\n'), head = (nl < 0 ? p : p.slice(0, nl)).trim(), body = nl < 0 ? '' : p.slice(nl + 1);
      const m = head.match(/^(\d{4}-\d{2}-\d{2})\s*[—–-]+\s*(.+)$/);
      if (!m) continue;
      const date = new Date(m[1] + 'T12:00:00');
      posts.push({ id: slug(m[1], m[2]), date, dateText: date.toLocaleDateString('en-US', { year: 'numeric', month: 'long', day: 'numeric' }), title: m[2].trim(), html: block(body), text: body });
    }
    return posts.sort((a, b) => b.date - a.date);
  }
  window.BomBlog = {
    load: base => fetch(base + 'posts.md', { cache: 'no-cache' }).then(r => r.text()).then(parse),
    // Rebase relative links written for /bom/blog/ so they also work on /bom/.
    rebase: (html, from) => from ? html.replace(/href="\.\.\//g, 'href="').replace(/href="\.\//g, 'href="blog/') : html,
    inline
  };
})();

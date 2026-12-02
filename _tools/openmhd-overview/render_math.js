// Replace TeX in an HTML fragment with static KaTeX markup (HTML for display,
// MathML for screen readers), so the published page needs only katex.min.css
// and its fonts, with no script.
//   $$ ... $$   display equation (flush left)      \( ... \)   inline math
// Each rendered formula is wrapped in <!--math--> ... <!--/math--> so the site
// builder can leave formulas out of its reading-time estimate.
// Usage: node render_math.js < in.html > out.html
const katex = require('katex');
const fs = require('fs');

const html = fs.readFileSync(0, 'utf8');
let display = 0, inline = 0;
const out = html.replace(/\$\$([\s\S]+?)\$\$|\\\(([\s\S]+?)\\\)/g, (m, d, i) => {
  const isDisplay = d !== undefined;
  const tex = (isDisplay ? d : i).trim();
  isDisplay ? display++ : inline++;
  const r = katex.renderToString(tex, {
    displayMode: isDisplay, fleqn: true, throwOnError: true, strict: 'error', output: 'htmlAndMathml',
  });
  return '<!--math-->' + r + '<!--/math-->';
});
if (/\$\$|\\\(|\\\)/.test(out.replace(/<!--math-->[\s\S]*?<!--\/math-->/g, ''))) {
  throw new Error('unrendered TeX delimiter left in the page');
}
process.stdout.write(out);
process.stderr.write(`KaTeX ${katex.version}: ${display} display, ${inline} inline\n`);

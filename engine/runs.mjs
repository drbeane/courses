// Runnable examples: a code block in a console-style box with a Run button. Used by engine/build.mjs
// and tools/check-runs.mjs. The button itself is in engine/run.js and the look is in engine/run.css;
// a page loads those two only if it has a runnable example.
//
// In a lesson, name the file after "run", and follow the code with its output:
//   ```python run total.py
//   print(2 + 3)
//   ```
//
//   ```text
//   5
//   ```
// The output is saved text that the button reveals. If the code calls input(), the button runs real
// Python in the browser instead, so the reader can type answers. The output is then a sample run,
// shown in print and if Python can't load. List the sample's answers in order, separated by "|":
//   ```text typed="40|20"
const RUN = /^```python run (\S+)[ \t]*\r?\n([\s\S]*?)^```[ \t]*\r?\n\s*?^```text(?: typed="([^"]*)")?[ \t]*\r?\n([\s\S]*?)^```[ \t]*$/gm;
const esc = (s) => s.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');

// Calls make(example) for each runnable example in md and puts what it returns in the example's place.
export function replaceRuns(md, make) {
  return md.replace(RUN, (_, file, code, typed, output) => {
    const lf = (s) => s.replace(/\r\n/g, '\n').replace(/\n$/, '');
    return make({ file, code: lf(code), output: lf(output), typed: typed ? typed.split('|') : [], live: /\binput\(/.test(code) });
  });
}

// Marks each typed answer in the sample output. An answer always ends its line.
function markTyped({ file, output, typed }, warn) {
  let html = '', rest = output;
  for (const answer of typed) {
    const at = `${rest}\n`.indexOf(`${answer}\n`);
    if (at < 0) { warn(`${file}: the typed answer "${answer}" is not in the output`); break; }
    html += `${esc(rest.slice(0, at))}<kbd>${esc(answer)}</kbd>`;
    rest = rest.slice(at + answer.length);
  }
  return html + esc(rest);
}

export function runHtml(run, folder, warn) {
  const live = run.live ? ` data-live="${esc(folder + run.file)}"` : '';
  return `<div class="run"${live}>
<div class="run-bar"><span class="run-file">${esc(run.file)}</span><button type="button" class="run-btn" aria-label="Run ${esc(run.file)}">Run</button></div>
<pre class="run-code"><code class="language-python">${esc(run.code)}\n</code></pre>
<div class="run-out" role="group" aria-label="Output of ${esc(run.file)}"><span class="run-cmd">$ python ${esc(run.file)}</span>\n${markTyped(run, warn)}</div>
</div>`;
}

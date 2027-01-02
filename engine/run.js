// The Run buttons on runnable examples (engine/runs.mjs). Run shows the output and turns into Reset,
// which hides it again. For code that calls input(), Run starts real Python (Pyodide), downloaded the
// first time a reader asks for it, and the reader types the answers.
(() => {
  const PYODIDE = 'https://cdn.jsdelivr.net/pyodide/v314.0.8/full/';
  const WAIT = 60000;

  // A page can't pause Python in the middle of a program to wait for typing. Instead, the program
  // runs from the top with the answers so far, and stops at the first input() that has none. Once the
  // reader answers, it runs again from the top with one more answer. This suits short programs that do
  // the same thing each time, not ones that use random numbers or the clock.
  // Typed answers sit between \x02 and \x03 in the output, so they can be colored.
  const RUNNER = `
import builtins, contextlib, io, os, traceback

class _NeedInput(BaseException):
    pass

def _run(code, path, answers):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w") as f:
        f.write(code)
    out, left = io.StringIO(), list(answers)
    def ask(prompt=""):
        out.write(str(prompt))
        if not left:
            raise _NeedInput
        answer = left.pop(0)
        out.write("\\x02" + answer + "\\x03\\n")
        return answer
    real, waiting = builtins.input, False
    builtins.input = ask
    try:
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(out):
            exec(compile(code, path, "exec"), {"__name__": "__main__"})
    except _NeedInput:
        waiting = True
    except SystemExit:
        pass
    except Exception as e:
        # Leave this function out of the traceback, so it reads as it would in a terminal.
        tb = e.__traceback__
        while tb and tb.tb_frame.f_code.co_filename != path:
            tb = tb.tb_next
        out.write("".join(traceback.format_exception(type(e), e, tb)))
    finally:
        builtins.input = real
    return [waiting, out.getvalue()]

_run
`;
  let python = null;
  const loadPython = () => {
    if (!python) {
      const start = import(`${PYODIDE}pyodide.mjs`).then((m) => m.loadPyodide({ indexURL: PYODIDE })).then((py) => {
        const run = py.runPython(RUNNER);
        return (code, path, answers) => {
          const list = py.toPy(answers);
          const result = run(code, path, list);
          const [waiting, text] = result.toJs();
          result.destroy();
          list.destroy();
          return { waiting, text };
        };
      });
      const late = new Promise((_, no) => setTimeout(() => no(new Error('Python took too long to load')), WAIT));
      python = Promise.race([start, late]);
      python.catch(() => { python = null; }); // so the next Run tries again
    }
    return python;
  };

  const el = (tag, cls, text) => {
    const e = document.createElement(tag);
    if (cls) e.className = cls;
    if (text) e.textContent = text;
    return e;
  };

  document.querySelectorAll('.run').forEach((box) => {
    const button = box.querySelector('.run-btn');
    const out = box.querySelector('.run-out');
    const file = box.querySelector('.run-file').textContent;
    const code = box.querySelector('.run-code').textContent;
    const saved = out.innerHTML;
    let turn = 0; // goes up on every Run and Reset, so a run that was reset while loading stops
    out.setAttribute('aria-live', 'polite');

    const label = (on) => {
      box.classList.toggle('on', on);
      button.textContent = on ? 'Reset' : 'Run';
      button.setAttribute('aria-label', `${on ? 'Reset' : 'Run'} ${file}`);
    };
    const begin = () => out.replaceChildren(el('span', 'run-cmd', `$ python ${file}`), '\n');

    async function live() {
      const mine = ++turn;
      const answers = [];
      begin();
      out.append(el('span', 'run-note', 'Starting Python. This can take several seconds the first time.'));
      let run;
      try {
        run = await loadPython();
      } catch (err) {
        if (mine !== turn) return;
        out.innerHTML = saved;
        out.prepend(el('span', 'run-note', 'Python could not load, so this is a sample run.'), '\n');
        return;
      }
      const step = () => {
        if (mine !== turn) return;
        const { waiting, text } = run(code, box.dataset.live, answers);
        begin();
        text.split(/(\x02[^\x03]*\x03)/).forEach((part) => out.append(part[0] === '\x02' ? el('kbd', '', part.slice(1, -1)) : part));
        if (!waiting) return;
        const form = el('form');
        const input = el('input');
        input.type = 'text';
        input.autocomplete = 'off';
        input.spellcheck = false;
        input.setAttribute('autocapitalize', 'off');
        input.setAttribute('enterkeyhint', 'enter');
        input.setAttribute('aria-label', text.slice(text.lastIndexOf('\n') + 1).trim() || 'Type your answer');
        form.append(input);
        form.addEventListener('submit', (e) => {
          e.preventDefault();
          answers.push(input.value.replace(/[\x02\x03]/g, ''));
          step();
        });
        out.append(form);
        // Put the cursor at the prompt, unless the reader has moved on to something else.
        const at = document.activeElement;
        if (!at || at === document.body || box.contains(at)) input.focus({ preventScroll: true });
      };
      step();
    }

    button.addEventListener('click', () => {
      const on = !box.classList.contains('on');
      label(on);
      if (on && box.dataset.live) live();
      else { turn++; out.innerHTML = saved; }
    });
  });
})();

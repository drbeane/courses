// Runs every runnable example (engine/runs.mjs) in the lessons and checks that the saved output
// matches what Python prints. Answers to input() come from the example's typed="..." list.
// Usage: node tools/check-runs.mjs [course]      (needs Python 3.11 or later as "python")
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import { spawnSync } from 'node:child_process';
import { replaceRuns } from '../engine/runs.mjs';

const courses = path.join(import.meta.dirname, '..', 'courses');
const tmp = fs.mkdtempSync(path.join(os.tmpdir(), 'check-runs-'));
// Python loads sitecustomize.py when it starts. This one makes input() show the answer it is given,
// as a terminal does.
fs.mkdirSync(path.join(tmp, 'site'));
fs.writeFileSync(path.join(tmp, 'site', 'sitecustomize.py'), `import builtins, json, os
_left = json.loads(os.environ["TYPED"])
def _ask(prompt=""):
    answer = _left.pop(0)
    print(prompt, answer, sep="")
    return answer
builtins.input = _ask
`);
let ok = 0, bad = 0;
for (const course of process.argv[2] ? [process.argv[2]] : fs.readdirSync(courses)) {
  const dir = path.join(courses, course, 'content/lessons');
  if (!fs.existsSync(dir)) continue;
  for (const f of fs.readdirSync(dir)) {
    replaceRuns(fs.readFileSync(path.join(dir, f), 'utf8'), ({ file, code, output, typed }) => {
      fs.writeFileSync(path.join(tmp, file), code + '\n');
      const r = spawnSync('python', [file], { cwd: tmp, encoding: 'utf8', env: { ...process.env, PYTHONPATH: path.join(tmp, 'site'), PYTHONIOENCODING: 'utf-8', TYPED: JSON.stringify(typed) } });
      if (r.error) throw r.error;
      // A traceback gives the file's full path, which is different on every machine.
      const names = (s) => s.replace(/File "[^"]*[\\/]([^"\\/]+)"/g, 'File "$1"').replace(/\r\n/g, '\n').trimEnd();
      const got = names(r.stdout + r.stderr);
      if (got === names(output)) ok++;
      else { bad++; console.error(`${course}/${f}: ${file} does not match its saved output. Python printed:\n${got}\n`); }
      return '';
    });
  }
}
fs.rmSync(tmp, { recursive: true, force: true });
console.log(`${ok} runnable examples match, ${bad} do not.`);
process.exit(bad ? 1 : 0);

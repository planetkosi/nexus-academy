// Runs Nexus Academy in a web worker and bridges its terminal I/O to the page.
// Output: Python print() -> postMessage -> <pre> on the page.
// Input:  Python input() blocks on Atomics.wait until the page writes a line
//         into the shared buffer. Requires a cross-origin isolated context
//         (coi-serviceworker.min.js provides that on static hosts).
import { loadPyodide } from 'https://cdn.jsdelivr.net/pyodide/v0.29.5/full/pyodide.mjs';

let flag = null; // Int32Array [ready, length]
let data = null; // Uint8Array payload

self.onmessage = async (event) => {
  const msg = event.data;
  if (msg.type !== 'init') return;

  flag = new Int32Array(msg.sab, 0, 2);
  data = new Uint8Array(msg.sab, 8);

  const pyodide = await loadPyodide();

  pyodide.registerJsModule('nx', {
    write: (text) => self.postMessage({ type: 'out', text }),
  });
  pyodide.globals.set('nx_flag', flag);
  pyodide.globals.set('nx_data', data);

  await pyodide.runPythonAsync(`
import sys, js
import builtins

class _Writer:
    def write(self, text):
        import nx
        nx.write(text)
    def flush(self):
        pass

sys.stdout = _Writer()
sys.stderr = _Writer()

_flag = nx_flag
_data = nx_data
_orig_input = builtins.input

def input(prompt=''):
    if prompt:
        print(prompt, end='')
    # Lost-wakeup safe: short waits re-check the flag.
    while js.Atomics.load(_flag, 0) == 0:
        js.Atomics.wait(_flag, 0, 0, 250)
    length = js.Atomics.load(_flag, 1)
    text = js.TextDecoder.new().decode(_data.slice(0, length))
    js.Atomics.store(_flag, 0, 0)
    print(text)
    return text

builtins.input = input
`);

  const source = await (await fetch('main.py')).text();
  pyodide.globals.set('__game_source', source);
  try {
    await pyodide.runPythonAsync(
      `exec(compile(__game_source, 'main.py', 'exec'), {'__name__': '__main__'})`
    );
  } catch (err) {
    self.postMessage({ type: 'out', text: '\n' + String(err) + '\n' });
  }
  self.postMessage({ type: 'done' });
};

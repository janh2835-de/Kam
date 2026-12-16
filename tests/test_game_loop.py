import subprocess
import unittest
import zipfile
from html.parser import HTMLParser
from pathlib import Path


ARCHIVE = Path(__file__).parents[1] / "Kaminwaechter-Android-Projekt-mit-APK-Build.zip"
HTML_PATH = "Kaminwaechter-Android-Projekt/app/src/main/assets/www/index.html"

NODE_HARNESS = r"""
const assert = require('node:assert/strict');
const fs = require('node:fs');
const vm = require('node:vm');

const elements = new Map();
const context = new Proxy({}, {
  get(_target, name) {
    if (name === 'createLinearGradient' || name === 'createRadialGradient') {
      return () => ({ addColorStop() {} });
    }
    return () => {};
  },
  set(target, name, value) {
    target[name] = value;
    return true;
  },
});
const callbacks = [];
const document = {
  getElementById(id) {
    if (!elements.has(id)) {
      elements.set(id, {
        getContext: () => context,
        style: {},
        value: '',
      });
    }
    return elements.get(id);
  },
};
const script = fs.readFileSync(0, 'utf8');
vm.runInNewContext(script, {
  document,
  location: { protocol: 'file:', hostname: '' },
  navigator: {},
  performance: { now: () => 0 },
  requestAnimationFrame: callback => callbacks.push(callback),
});

function tick(timestamp) {
  const loop = [...callbacks].reverse().find(callback => callback.name === 'loop');
  assert.ok(loop, 'game loop callback should be scheduled');
  loop(timestamp);
}

const clock = document.getElementById('clock');
const pause = document.getElementById('pause');
assert.equal(clock.textContent, 'Tag 1 · 08:00');
tick(1300);
assert.equal(clock.textContent, 'Tag 1 · 08:05');

pause.onclick();
tick(3000);
assert.equal(clock.textContent, 'Tag 1 · 08:05', 'paused time must not advance the game');

pause.onclick();
tick(4300);
assert.equal(clock.textContent, 'Tag 1 · 08:10', 'resuming must allow the next game tick');
"""


class ScriptCollector(HTMLParser):
    def __init__(self):
        super().__init__()
        self.scripts = []
        self.current = None

    def handle_starttag(self, tag, attrs):
        if tag == "script":
            self.current = []

    def handle_data(self, data):
        if self.current is not None:
            self.current.append(data)

    def handle_endtag(self, tag):
        if tag == "script" and self.current is not None:
            self.scripts.append("".join(self.current))
            self.current = None


class GameLoopTests(unittest.TestCase):
    def test_pause_stops_game_clock_until_resumed(self):
        with zipfile.ZipFile(ARCHIVE) as archive:
            html = archive.read(HTML_PATH).decode("utf-8")

        parser = ScriptCollector()
        parser.feed(html)
        game_script = next(script for script in parser.scripts if "let last=0" in script)
        result = subprocess.run(
            ["node", "-e", NODE_HARNESS],
            input=game_script,
            text=True,
            capture_output=True,
            check=False,
        )
        self.assertEqual(result.returncode, 0, result.stderr)


if __name__ == "__main__":
    unittest.main()

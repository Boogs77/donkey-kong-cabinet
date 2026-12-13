// Adds the artwork of the running game on top of the ESPHome web page.
// The game name comes from the "Pic ..." text sensor; pictures are loaded by the browser.
// Add ?demo=dkong to the page address to preview a game without playing it.
(function () {
  // Always use the dark theme: press the page's own theme switch once if it starts light.
  let tries = 0;
  const darken = setInterval(() => {
    const app = document.querySelector('esp-app');
    const toggle = app && app.shadowRoot && app.shadowRoot.querySelector('#scheme');
    const scheme = document.documentElement.style.colorScheme;
    if (toggle && scheme) {
      if (scheme === 'light') toggle.click();
      clearInterval(darken);
    } else if (++tries > 100) {
      clearInterval(darken);
    }
  }, 200);
  const base = 'https://adb.arcadeitalia.net/media/mame/machines/';
  const demo = new URLSearchParams(location.search).get('demo');
  const box = document.createElement('div');
  box.style.cssText = 'font-family:system-ui,sans-serif;text-align:center;padding:10px;max-width:720px;margin:auto';
  document.body.prepend(box);
  let current = null;

  function picture(type, name, label, height) {
    const img = document.createElement('img');
    img.src = base + name + '/' + type;
    img.alt = label;
    img.style.cssText = 'max-width:100%;max-height:' + height + 'px;margin:4px;vertical-align:bottom';
    img.onerror = () => {
      const note = document.createElement('div');
      note.textContent = label + ': picture not available';
      img.replaceWith(note);
    };
    return img;
  }

  function show(name) {
    if (name === current) return;
    current = name;
    box.textContent = '';
    if (!/^[a-z0-9_]+$/i.test(name) || name === 'nothing_ingame') {
      box.textContent = 'No game running';
      return;
    }
    const top = document.createElement('div');
    top.appendChild(picture('marquee', name, 'Marquee', 160));
    const bottom = document.createElement('div');
    bottom.appendChild(picture('ingame', name, 'Screenshot', 300));
    bottom.appendChild(picture('cabinet', name, 'Cabinet', 300));
    const credit = document.createElement('div');
    credit.textContent = 'Pictures: Arcade Database by motoschifo - adb.arcadeitalia.net';
    credit.style.cssText = 'font-size:12px;opacity:.7';
    box.append(top, bottom, credit);
  }

  if (demo) { show(demo); return; }
  show('nothing_ingame');
  const source = new EventSource('/events');
  source.addEventListener('state', event => {
    const data = JSON.parse(event.data);
    const id = data.name_id || data.id || '';
    if (!/^text_sensor[\/-]pic[ _]/i.test(id)) return;
    show(String(data.value !== undefined ? data.value : data.state).trim());
  });
})();

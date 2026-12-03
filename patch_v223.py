import pathlib
import re
import zipfile

CSS_PATCH = r'''
<style id="portrait-minimal-v223">
  #portraitViewBar { display: none; }

  body.portrait-mode:not(.dex-mode) {
    overflow: hidden !important;
    padding-top: env(safe-area-inset-top, 0px);
    padding-bottom: env(safe-area-inset-bottom, 0px);
    touch-action: manipulation;
  }

  /* Header compatto a singola riga */
  body.portrait-mode:not(.dex-mode) header,
  body.portrait-mode:not(.dex-mode) .topbar,
  body.portrait-mode:not(.dex-mode) .header {
    height: 42px !important;
    min-height: 42px !important;
    padding: 0 8px !important;
    gap: 5px !important;
    flex-wrap: nowrap !important;
    overflow-x: auto !important;
  }

  body.portrait-mode:not(.dex-mode) .brand-sub,
  body.portrait-mode:not(.dex-mode) .dex-only,
  body.portrait-mode:not(.dex-mode) #dexBrowser,
  body.portrait-mode:not(.dex-mode) .dex-browser,
  body.portrait-mode:not(.dex-mode) .dex-splitter {
    display: none !important;
  }

  /* Barra switch viste Portrait */
  body.portrait-mode:not(.dex-mode) #portraitViewBar {
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 5px;
    padding: 6px 8px;
    background: #0a0d13;
    border-bottom: 1px solid rgba(255, 255, 255, 0.12);
    z-index: 60;
    position: relative;
  }

  #portraitViewBar button {
    height: 34px;
    border-radius: 8px;
    border: 1px solid rgba(255, 255, 255, 0.16);
    background: #151c27;
    color: #9ba9be;
    font-size: 11px;
    font-weight: 800;
    letter-spacing: 0.4px;
    text-transform: uppercase;
  }

  #portraitViewBar button.active {
    background: linear-gradient(180deg, #00d2ff 0%, #0077b6 100%);
    color: #041018;
    border-color: #6ce7ff;
    box-shadow: 0 0 10px rgba(0, 210, 255, 0.35);
  }

  /* Contenitore principale impilato in verticale */
  body.portrait-mode:not(.dex-mode) [data-sl-role="console"] {
    display: flex !important;
    flex-direction: column !important;
    height: calc(100dvh - 88px - env(safe-area-inset-top, 0px) - env(safe-area-inset-bottom, 0px)) !important;
    overflow-y: auto !important;
    overflow-x: hidden !important;
    padding: 6px !important;
    gap: 6px !important;
  }

  body.portrait-mode:not(.dex-mode) [data-sl-role="deck-a"],
  body.portrait-mode:not(.dex-mode) [data-sl-role="deck-b"],
  body.portrait-mode:not(.dex-mode) [data-sl-role="mixer"] {
    width: 100% !important;
    max-width: 100% !important;
    min-width: 0 !important;
  }

  /* ===== VISTA MINIMAL (DEFAULT): onde + 2 fader + EQ + PLAY/CUE/SYNC + crossfader ===== */
  body.portrait-mode[data-pview="minimal"]:not(.dex-mode) [data-sl-role="platter"],
  body.portrait-mode[data-pview="minimal"]:not(.dex-mode) [data-sl-role="pads"],
  body.portrait-mode[data-pview="minimal"]:not(.dex-mode) [data-sl-role="extra"] {
    display: none !important;
  }

  body.portrait-mode[data-pview="minimal"]:not(.dex-mode) [data-sl-role="deck-a"] { order: 1; flex: 0 0 auto !important; }
  body.portrait-mode[data-pview="minimal"]:not(.dex-mode) [data-sl-role="deck-b"] { order: 2; flex: 0 0 auto !important; }
  body.portrait-mode[data-pview="minimal"]:not(.dex-mode) [data-sl-role="mixer"]  { order: 3; flex: 1 1 auto !important; }

  body.portrait-mode[data-pview="minimal"]:not(.dex-mode) [data-sl-role="wave"] {
    height: 62px !important;
    min-height: 54px !important;
    width: 100% !important;
  }

  /* ===== VISTA PIATTO A / PIATTO B: singolo 1210 full-width per scratch e cueing ===== */
  body.portrait-mode[data-pview="deckA"]:not(.dex-mode) [data-sl-role="deck-b"],
  body.portrait-mode[data-pview="deckA"]:not(.dex-mode) [data-sl-role="mixer"],
  body.portrait-mode[data-pview="deckB"]:not(.dex-mode) [data-sl-role="deck-a"],
  body.portrait-mode[data-pview="deckB"]:not(.dex-mode) [data-sl-role="mixer"] {
    display: none !important;
  }

  body.portrait-mode[data-pview="deckA"]:not(.dex-mode) [data-sl-role="deck-a"],
  body.portrait-mode[data-pview="deckB"]:not(.dex-mode) [data-sl-role="deck-b"] {
    flex: 1 1 auto !important;
  }

  body.portrait-mode[data-pview="deckA"]:not(.dex-mode) [data-sl-role="platter"],
  body.portrait-mode[data-pview="deckB"]:not(.dex-mode) [data-sl-role="platter"] {
    width: min(76vw, 315px) !important;
    height: min(76vw, 315px) !important;
    margin: 8px auto !important;
  }

  /* ===== VISTA STEMS / FX / PAD ===== */
  body.portrait-mode[data-pview="stems"]:not(.dex-mode) [data-sl-role="platter"] {
    display: none !important;
  }

  /* Target comodi per i pollici */
  body.portrait-mode:not(.dex-mode) button[id*="play" i],
  body.portrait-mode:not(.dex-mode) button[id*="cue" i],
  body.portrait-mode:not(.dex-mode) button[id*="sync" i],
  body.portrait-mode:not(.dex-mode) .transport-btn {
    min-height: 44px !important;
    font-size: 13px !important;
    font-weight: 800 !important;
  }

  body.portrait-mode:not(.dex-mode) input[type="range"][id*="cross" i],
  body.portrait-mode:not(.dex-mode) [id*="crossfader" i] {
    width: 100% !important;
    min-height: 44px !important;
  }

  /* Modali Libreria, Suno, YouTube e Impostazioni adattati in verticale */
  body.portrait-mode:not(.dex-mode) .modal-card,
  body.portrait-mode:not(.dex-mode) .modal-box,
  body.portrait-mode:not(.dex-mode) .modal-content {
    width: 96vw !important;
    max-width: 96vw !important;
    max-height: 88dvh !important;
    padding: 12px !important;
  }
</style>
'''

JS_PATCH = r'''
<script id="portrait-minimal-controller-v223">
(function () {
  function tagRoles() {
    if (document.querySelector('[data-sl-role="console"]')) return;

    const volA = document.getElementById('volFillA') || document.querySelector('[id*="crossfader" i], [class*="mixer" i]');
    let deckA = document.querySelector('#deckA, .deck-a, [data-deck="A"]');
    let deckB = document.querySelector('#deckB, .deck-b, [data-deck="B"]');
    let mixer = document.querySelector('#mixer, #mixerPanel, .mixer-col, .center-mixer, .mixer');

    if ((!deckA || !deckB || !mixer) && volA) {
      let node = volA.parentElement;
      while (node && node !== document.body) {
        const kids = Array.from(node.children).filter(el => el.tagName !== 'SCRIPT' && el.tagName !== 'STYLE');
        if (kids.length === 3 && node.getBoundingClientRect().width > 250) {
          deckA = deckA || kids[0];
          mixer = mixer || kids[1];
          deckB = deckB || kids[2];
          node.setAttribute('data-sl-role', 'console');
          break;
        }
        node = node.parentElement;
      }
    }

    const consoleEl = document.querySelector('[data-sl-role="console"]') ||
      (deckA && deckA.parentElement) ||
      document.querySelector('.console-grid, .studio-main, main');

    if (consoleEl) consoleEl.setAttribute('data-sl-role', 'console');
    if (deckA) deckA.setAttribute('data-sl-role', 'deck-a');
    if (deckB) deckB.setAttribute('data-sl-role', 'deck-b');
    if (mixer) mixer.setAttribute('data-sl-role', 'mixer');

    document.querySelectorAll('.platter-wrap, .turntable, .vinyl-wrap, [id*="platter" i], [class*="platter" i], [class*="turntable" i]').forEach(el => {
      if (!el.closest('[data-sl-role="platter"]')) el.setAttribute('data-sl-role', 'platter');
    });

    document.querySelectorAll('.pads-section, .pad-grid, [class*="pads" i]').forEach(el => {
      if (!el.closest('[data-sl-role="pads"]')) el.setAttribute('data-sl-role', 'pads');
    });

    document.querySelectorAll('.fx-panel, .stems-section, [class*="stems" i], [id*="fxPanel" i]').forEach(el => {
      if (!el.closest('[data-sl-role="extra"]') && !el.closest('.modal-card, .modal-box, .modal-content')) {
        el.setAttribute('data-sl-role', 'extra');
      }
    });

    document.querySelectorAll('canvas[id*="wave" i], canvas[class*="wave" i], .waveform-wrap').forEach(el => {
      el.setAttribute('data-sl-role', 'wave');
    });
  }

  function ensurePortraitBar() {
    if (document.getElementById('portraitViewBar')) return;
    const bar = document.createElement('div');
    bar.id = 'portraitViewBar';
    bar.innerHTML =
      '<button data-pview="minimal" class="active">MINIMAL</button>' +
      '<button data-pview="deckA">PIATTO A</button>' +
      '<button data-pview="deckB">PIATTO B</button>' +
      '<button data-pview="stems">STEMS/FX</button>';
    const header = document.querySelector('header, .topbar, .header');
    if (header && header.parentNode) {
      header.parentNode.insertBefore(bar, header.nextSibling);
    } else {
      document.body.prepend(bar);
    }
    bar.addEventListener('click', function (e) {
      const btn = e.target.closest('button[data-pview]');
      if (btn) setPortraitView(btn.dataset.pview);
    });
  }

  function setPortraitView(view) {
    document.body.dataset.pview = view;
    try { localStorage.setItem('sl1210_portrait_view_v223', view); } catch (_) {}
    document.querySelectorAll('#portraitViewBar button').forEach(function (b) {
      b.classList.toggle('active', b.dataset.pview === view);
    });
    requestAnimationFrame(function () { window.dispatchEvent(new Event('resize')); });
  }

  function applyLayoutMode() {
    tagRoles();
    ensurePortraitBar();
    const isDex = document.body.classList.contains('dex-mode');
    const isPortrait = !isDex && window.innerHeight > window.innerWidth && window.innerWidth <= 860;
    document.body.classList.toggle('portrait-mode', isPortrait);
    if (isPortrait && !document.body.dataset.pview) {
      let saved = 'minimal';
      try { saved = localStorage.getItem('sl1210_portrait_view_v223') || 'minimal'; } catch (_) {}
      setPortraitView(saved);
    }
    requestAnimationFrame(function () { window.dispatchEvent(new Event('resize')); });
  }

  window.addEventListener('resize', applyLayoutMode);
  window.addEventListener('orientationchange', function () { setTimeout(applyLayoutMode, 140); });
  document.addEventListener('DOMContentLoaded', applyLayoutMode);
  setTimeout(applyLayoutMode, 200);
})();
</script>
'''

def patch_text(filename: str, text: str) -> str:
    if filename.endswith("app/build.gradle.kts"):
        text = re.sub(r"versionCode\s*=\s*\d+", "versionCode = 24", text)
        text = re.sub(r'versionName\s*=\s*"[^"]+"', 'versionName = "2.23"', text)
    elif filename.endswith("AndroidManifest.xml"):
        text = re.sub(r'android:screenOrientation="[^"]+"', 'android:screenOrientation="fullUser"', text)
        cfg = "orientation|screenSize|screenLayout|smallestScreenSize|keyboard|keyboardHidden|navigation|density|uiMode"
        if "android:configChanges=" in text:
            text = re.sub(r'android:configChanges="[^"]+"', f'android:configChanges="{cfg}"', text)
    elif filename.endswith("MainActivity.kt"):
        for orient in (
            "SCREEN_ORIENTATION_SENSOR_LANDSCAPE",
            "SCREEN_ORIENTATION_USER_LANDSCAPE",
            "SCREEN_ORIENTATION_REVERSE_LANDSCAPE",
            "SCREEN_ORIENTATION_LANDSCAPE",
        ):
            text = text.replace(orient, "SCREEN_ORIENTATION_FULL_USER")
    elif filename.endswith("assets/index.html") and 'id="portrait-minimal-v223"' not in text:
        text = text.replace("</head>", CSS_PATCH + "\n</head>", 1)
        text = text.replace("</body>", JS_PATCH + "\n</body>", 1)
    return text

def patch_extracted_tree(root: pathlib.Path) -> int:
    targets = ("app/build.gradle.kts", "AndroidManifest.xml", "MainActivity.kt", "assets/index.html")
    count = 0
    for p in root.rglob("*"):
        if p.is_file():
            rel = p.as_posix()
            if any(rel.endswith(t) for t in targets):
                orig = p.read_text(encoding="utf-8", errors="strict")
                updated = patch_text(rel, orig)
                if updated != orig:
                    p.write_text(updated, encoding="utf-8")
                    count += 1
                    print("Patched:", rel)
    return count

def patch_zip_file(src_zip: pathlib.Path, dst_zip: pathlib.Path) -> None:
    with zipfile.ZipFile(src_zip, "r") as zin, zipfile.ZipFile(dst_zip, "w", zipfile.ZIP_DEFLATED) as zout:
        for item in zin.infolist():
            data = zin.read(item.filename)
            if item.filename.endswith(("app/build.gradle.kts", "AndroidManifest.xml", "MainActivity.kt", "assets/index.html")):
                data = patch_text(item.filename, data.decode("utf-8")).encode("utf-8")
            zout.writestr(item, data)
    print("Creato:", dst_zip.name)

if __name__ == "__main__":
    cwd = pathlib.Path(".")
    zips = sorted(cwd.glob("*.zip"))
    if zips and not (cwd / "app/build.gradle.kts").exists():
        patch_zip_file(zips[-1], cwd / "sl1210_v223_update.zip")
    patched = patch_extracted_tree(cwd)
    print(f"Patch v2.23 completata ({patched} file aggiornati).")
  

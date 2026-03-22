#!/usr/bin/env python3
"""Embed Info.md into physics IPSP info.html so the page works with file:// (no fetch)."""
import os

BASE = os.path.dirname(os.path.abspath(__file__))
DIRS = [
    "physics-ipsp-honorous",
    "physics-ipsp-master",
]

# Script that prefers embedded content and runs after load (so marked is ready)
NEW_SCRIPT = """    <script>
        var infoMd = '';
        function renderInfo() {
            var el = document.getElementById('info-md-embed');
            var md = el && el.value ? el.value.trim() : '';
            if (md) {
                infoMd = md;
                document.getElementById('content').innerHTML = typeof marked !== 'undefined' ? marked.parse(md) : md;
            } else {
                fetch('Info.md').then(function(r) { return r.text(); })
                    .then(function(md) {
                        infoMd = md;
                        document.getElementById('content').innerHTML = typeof marked !== 'undefined' ? marked.parse(md) : md;
                    })
                    .catch(function() {
                        document.getElementById('content').innerHTML = '<p style="color:#9b59b6">No se pudo cargar Info.md.</p>';
                    });
            }
        }
        if (document.readyState === 'complete') renderInfo(); else window.addEventListener('load', renderInfo);
        document.getElementById('copy-info-btn').onclick = function() {
            if (!infoMd) return;
            navigator.clipboard.writeText(infoMd).then(function() {
                var t = this.textContent; this.textContent = 'Copiado'; var btn = this;
                setTimeout(function() { btn.textContent = t; }, 2000);
            }.bind(this)).catch(function() { alert('No se pudo copiar.'); });
        };
    </script>"""

def main():
    for dirname in DIRS:
        dirpath = os.path.join(BASE, dirname)
        mdpath = os.path.join(dirpath, "Info.md")
        htmlpath = os.path.join(dirpath, "info.html")
        if not os.path.isfile(mdpath) or not os.path.isfile(htmlpath):
            continue
        with open(mdpath, "r", encoding="utf-8") as f:
            md_content = f.read()
        with open(htmlpath, "r", encoding="utf-8") as f:
            html = f.read()
        old_block = """    <div class="content" id="content">
        <div class="loading">Cargando información...</div>
    </div>

    <script>
        var infoMd = '';
        fetch('Info.md')
            .then(r => r.text())
            .then(md => {
                infoMd = md;
                document.getElementById('content').innerHTML = marked.parse(md);
            })
            .catch(() => {
                document.getElementById('content').innerHTML = '<p style="color:#9b59b6">No se pudo cargar Info.md</p>';
            });
        document.getElementById('copy-info-btn').onclick = function() {
            if (!infoMd) return;
            navigator.clipboard.writeText(infoMd).then(() => {
                var t = this.textContent; this.textContent = 'Copiado'; var btn = this;
                setTimeout(() => { btn.textContent = t; }, 2000);
            }.bind(this)).catch(() => alert('No se pudo copiar.'));
        };
    </script>"""
        new_block = """    <div class="content" id="content">
        <div class="loading">Cargando información...</div>
    </div>
    <textarea id="info-md-embed" style="display:none">""" + md_content + """</textarea>
    """ + NEW_SCRIPT
        if old_block not in html:
            print("Old block not found in", htmlpath)
            continue
        html = html.replace(old_block, new_block, 1)
        with open(htmlpath, "w", encoding="utf-8") as f:
            f.write(html)
        print("Updated", htmlpath)

if __name__ == "__main__":
    main()

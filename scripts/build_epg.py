#!/usr/bin/env python3
"""Build a combined XMLTV guide using the private channel selection."""
import gzip
import json
import os
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
INVENTORY = ROOT / "inventory" / "channels.json"
SELECTION = Path(os.environ.get("SELECTION_FILE", "config/selection.json"))
OUT = ROOT / "epg.xml"
GZ = ROOT / "epg.xml.gz"
VALIDATION = ROOT / "validation.json"

def download(url):
    req = urllib.request.Request(url, headers={"User-Agent": "ottlat-guia/1.0"})
    with urllib.request.urlopen(req, timeout=90) as response:
        return response.read()

def raw_url(source):
    # Sources published through GitHub Pages Actions can provide a direct XML URL.
    if source.get("direct_url"):
        return source["direct_url"]
    path = source["xml_path"]
    if source["branch"] == "gh-pages":
        return f'https://raw.githubusercontent.com/ottlat/{source["repo"]}/gh-pages/{path}'
    return f'https://raw.githubusercontent.com/ottlat/{source["repo"]}/main/{path}'

def main():
    inventory = json.loads(INVENTORY.read_text(encoding="utf-8"))
    selection = json.loads(SELECTION.read_text(encoding="utf-8"))
    selected = set(selection.get("selected_channels", []))
    if not selected:
        raise SystemExit("La selección privada está vacía; no se publicará una guía vacía.")
    known = {c["id"] for c in inventory["channels"]}
    unknown = sorted(selected - known)
    if unknown:
        raise SystemExit(f"Hay {len(unknown)} IDs que no existen en el inventario: {unknown[:10]}")

    channels = {}
    programmes = {}
    source_report = []
    errors = []
    source_channel_ids = {}
    for channel in inventory["channels"]:
        source_channel_ids.setdefault(channel["source"], set()).add(channel["id"])

    for source in inventory["sources"]:
        # Optional sources are queried only when at least one of their channels is selected.
        if source.get("optional") and not (selected & source_channel_ids.get(source["repo"], set())):
            source_report.append({"repo": source["repo"], "status": "skipped",
                                  "reason": "No hay canales de esta fuente seleccionados"})
            continue
        try:
            data = download(raw_url(source))
            root = ET.fromstring(data)
            found_channels = 0
            found_programmes = 0
            for node in root.findall("channel"):
                cid = node.get("id")
                if cid in selected and cid not in channels:
                    channels[cid] = node
                    found_channels += 1
            for node in root.findall("programme"):
                cid = node.get("channel")
                if cid in selected:
                    key = (cid, node.get("start"), node.get("stop"), (node.findtext("title") or "").strip())
                    if key not in programmes:
                        programmes[key] = node
                        found_programmes += 1
            source_report.append({"repo": source["repo"], "status": "ok",
                                  "selected_channels_found": found_channels,
                                  "programmes": found_programmes})
        except Exception as exc:
            errors.append({"repo": source["repo"], "error": str(exc)})
            source_report.append({"repo": source["repo"], "status": "error", "error": str(exc)})

    missing = sorted(selected - set(channels))
    if errors:
        raise SystemExit("No se pudo leer una o más fuentes; se cancela la publicación para evitar una guía incompleta: " +
                         json.dumps(errors, ensure_ascii=False))
    if missing:
        raise SystemExit(f"No se encontró XML para {len(missing)} canales seleccionados: {missing[:20]}")

    tv = ET.Element("tv", {"generator-info-name": "ottlat/guia",
                           "generator-info-url": "https://github.com/ottlat/guia"})
    for cid in sorted(channels):
        tv.append(channels[cid])
    for node in sorted(programmes.values(), key=lambda n: (n.get("start", ""), n.get("channel", ""))):
        tv.append(node)
    xml = ET.tostring(tv, encoding="utf-8", xml_declaration=True)
    OUT.write_bytes(xml)
    GZ.write_bytes(gzip.compress(xml, compresslevel=9, mtime=0))
    report = {"status": "ok", "selected_channels": len(selected),
              "published_channels": len(channels), "programmes": len(programmes),
              "missing_channels": missing, "sources": source_report}
    VALIDATION.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(report, ensure_ascii=False, indent=2))

if __name__ == "__main__":
    main()

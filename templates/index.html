import json
import os
import re
import io
import unicodedata
import logging
from pathlib import Path

import httpx
import pandas as pd
from openpyxl import load_workbook
from bs4 import BeautifulSoup
from flask import Flask, render_template, request, jsonify

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = Flask(__name__)

GDRIVE_FILE_ID = os.environ.get("GDRIVE_FILE_ID", "18ylKTce78zSdEpeJ8tBbPchPIGs-kG4w")
RELOAD_KEY     = os.environ.get("RELOAD_KEY", "iuris2026!")
GDRIVE_URL     = f"https://docs.google.com/spreadsheets/d/{GDRIVE_FILE_ID}/export?format=xlsx"

# ---------------------------------------------------------------------------
# Chargement des données
# ---------------------------------------------------------------------------
def parse_excel(content: bytes) -> list:
    sheets = pd.read_excel(io.BytesIO(content), sheet_name=None)
    wb     = load_workbook(io.BytesIO(content))
    url_map = {}
    for sheet_name in wb.sheetnames:
        ws = wb[sheet_name]
        for row in ws.iter_rows():
            for cell in row:
                if cell.hyperlink and cell.value:
                    url_map[str(cell.value).strip()] = cell.hyperlink.target
    all_rows = []
    for sheet_name, df in sheets.items():
        if sheet_name == "2021-2024":
            df.columns = df.iloc[0]
            df = df.iloc[1:].reset_index(drop=True)
        for _, row in df.iterrows():
            r = {}
            for col in df.columns:
                val = row.get(col, None)
                if pd.notna(val):
                    r[str(col).strip()] = str(val)
            all_rows.append(r)
    trimmed = []
    for r in all_rows:
        arret    = r.get("Arrêt", "").strip()
        parution = r.get("Date de parution", "")
        decision = r.get("Date de la décision", "")
        trimmed.append({
            "arret":    arret,
            "parution": parution.split(" ")[0] if "00:00:00" in parution else parution,
            "decision": decision.split(" ")[0] if "00:00:00" in decision else decision,
            "objet":    r.get("Objet", ""),
            "articles": r.get("Articles", ""),
            "resume":   r.get("Résumé", ""),
            "langue":   r.get("Langue", "").strip() if r.get("Langue") else "",
            "interet":  r.get("Arrêt d'intérêt", "").strip() if r.get("Arrêt d'intérêt") else r.get("Arrêt d intérêt", ""),
            "admis":    r.get("Admis/rejeté", ""),
            "peine":    r.get("Peine prononcée", ""),
            "url":      url_map.get(arret, ""),
        })
    return [r for r in trimmed if r["arret"]]


def load_from_gdrive():
    logger.info("Chargement depuis Google Drive...")
    resp = httpx.get(GDRIVE_URL, timeout=60, follow_redirects=True)
    resp.raise_for_status()
    data  = parse_excel(resp.content)
    by_id = {r["arret"]: r for r in data}
    logger.info(f"=== {len(data)} arrêts chargés ===")
    return data, by_id


def load_from_local():
    local = Path(__file__).parent / "arrets.json"
    if local.exists():
        with open(local, encoding="utf-8") as f:
            data = json.load(f)
        by_id = {r["arret"]: r for r in data if r.get("arret")}
        logger.info(f"=== {len(data)} arrêts chargés (local) ===")
        return data, by_id
    return [], {}


try:
    ARRETS, ARRETS_BY_ID = load_from_gdrive()
except Exception as e:
    logger.warning(f"Google Drive inaccessible ({e}), chargement local.")
    ARRETS, ARRETS_BY_ID = load_from_local()


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------
def normalize(text):
    text = text.lower()
    text = unicodedata.normalize("NFD", text)
    return "".join(c for c in text if unicodedata.category(c) != "Mn")


def score_arret(arret, query_words):
    score = 0
    for word in query_words:
        w = normalize(word)
        if w in normalize(arret.get("objet",    "")): score += 4
        if w in normalize(arret.get("resume",   "")): score += 2
        if w in normalize(arret.get("articles", "")): score += 3
        if w in normalize(arret.get("arret",    "")): score += 5
    if arret.get("interet") == "oui":
        score += 1
    return score


# ---------------------------------------------------------------------------
# Routes
# ---------------------------------------------------------------------------
@app.route("/")
def index():
    return render_template("index.html", total=len(ARRETS))


@app.route("/reload")
def reload_data():
    global ARRETS, ARRETS_BY_ID
    key = request.args.get("key", "")
    if key != RELOAD_KEY:
        return jsonify({"error": "Clé invalide"}), 403
    try:
        ARRETS, ARRETS_BY_ID = load_from_gdrive()
        return jsonify({"status": "ok", "arrets": len(ARRETS)})
    except Exception as e:
        return jsonify({"error": str(e)}), 500


@app.route("/api/search")
def search():
    query     = request.args.get("q", "").strip()
    infraction = request.args.get("infraction", "").strip()
    article   = request.args.get("article", "").strip()
    annee     = request.args.get("annee", "").strip()
    interet   = request.args.get("interet", "").strip()
    page      = int(request.args.get("page", 1))
    per_page  = 20

    query_words = query.split() if query else []
    results = []

    for arret in ARRETS:
        if infraction and not normalize(arret.get("objet", "")).startswith(normalize(infraction)):
            continue
        if article and normalize(article) not in normalize(arret.get("articles", "")):
            continue
        if annee and not (arret.get("decision", "").startswith(annee) or
                          arret.get("parution",  "").startswith(annee)):
            continue
        if interet and arret.get("interet") != "oui":
            continue
        score = score_arret(arret, query_words) if query_words else 1
        if score > 0 or not query_words:
            results.append((score, arret))

    results.sort(key=lambda x: x[0], reverse=True)
    total        = len(results)
    start        = (page - 1) * per_page
    page_results = [r for _, r in results[start:start + per_page]]

    return jsonify({"total": total, "page": page, "per_page": per_page, "results": page_results})


@app.route("/api/filters")
def filters():
    infractions = {}
    articles    = {}
    for arret in ARRETS:
        if arret.get("objet"):
            key = arret["objet"].split("/")[0].split(";")[0].strip()
            if key:
                infractions[key] = infractions.get(key, 0) + 1
        if arret.get("articles"):
            for a in re.split(r"[;/,]", arret["articles"]):
                a = a.strip()
                if a and len(a) < 25 and re.search(r"\d", a):
                    articles[a] = articles.get(a, 0) + 1
    return jsonify({
        "infractions": sorted(infractions.items(), key=lambda x: x[1], reverse=True),
        "articles":    sorted(articles.items(),    key=lambda x: x[1], reverse=True)[:200]
    })


@app.route("/api/arret/<path:arret_id>")
def get_arret(arret_id):
    arret = ARRETS_BY_ID.get(arret_id)
    url   = arret.get("url") if arret else None
    if not url:
        cid = re.sub(r"[^A-Za-z0-9_/.-]", "", arret_id)[:40]
        url = ("https://www.bger.ch/ext/eurospider/live/fr/php/aza/http/index.php"
               f"?lang=fr&type=show_document&highlight_docid=aza://{cid}")
    try:
        resp = httpx.get(url, timeout=20,
                         headers={"User-Agent": "Mozilla/5.0"}, follow_redirects=True)
        soup = BeautifulSoup(resp.text, "html.parser")
        for tag in soup(["script","style","nav","header","footer"]): tag.decompose()
        lines = [l.rstrip() for l in soup.get_text(separator="\n").splitlines() if l.strip()]
        text  = "\n".join(lines)[:20000]

        atf_refs = sorted(set(re.findall(r"ATF\s+\d{2,3}\s+[IVX]+\s+\d+", text)))
        tf_refs  = sorted(set(
            r for r in re.findall(r"\b[0-9][A-Z]{1,2}_\d{1,4}/20\d{2}\b", text)
            if r != arret_id
        ))
        return jsonify({
            "arret_id":   arret_id,
            "url":        url,
            "text":       text,
            "atf_refs":   atf_refs,
            "tf_in_base": [{"id": r,
                             "objet":    ARRETS_BY_ID[r].get("objet",    ""),
                             "decision": ARRETS_BY_ID[r].get("decision", "")}
                           for r in tf_refs if r in ARRETS_BY_ID],
            "tf_other":   [r for r in tf_refs if r not in ARRETS_BY_ID][:20],
        })
    except Exception as e:
        return jsonify({"error": str(e)}), 500


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)

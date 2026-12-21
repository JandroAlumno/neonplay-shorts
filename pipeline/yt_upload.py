#!/usr/bin/env python3
"""Sube uno o varios Shorts a Luna en Pánico (antes NEON PLAY) con la API oficial de YouTube (solo librería estándar).

Uso: python3 pipeline/yt_upload.py uploads/<nombre>.json
Manifiesto: {"video", "title", "description", "tags": [], "publishAt": "ISO 8601 opcional"}
o una lista de ellos (lote). En lote: no sube nada cuyo título ya esté en los últimos 50 vídeos del canal
(publicados o programados), y si la hora ya pasó (o faltan menos de 15 min) lo mueve a la siguiente media hora libre.
Credenciales (solo por variables de entorno): YT_CLIENT_ID, YT_CLIENT_SECRET, YT_REFRESH_TOKEN.
"""
import json, os, sys, datetime as dt, urllib.error, urllib.parse, urllib.request

CHANNEL_ID = "UCDssxtaqOIDadQCc0dzT8sg"  # Luna en Pánico (antes NEON PLAY)


def call(req):
    try:
        with urllib.request.urlopen(req, timeout=300) as r:
            return r.headers, json.loads(r.read() or b"{}")
    except urllib.error.HTTPError as e:
        sys.exit(f"ERROR HTTP {e.code}: {e.read().decode(errors='replace')[:800]}")


def main(path):
    with open(path, encoding="utf-8") as f:
        man = json.load(f)
    form = urllib.parse.urlencode({
        "client_id": os.environ["YT_CLIENT_ID"],
        "client_secret": os.environ["YT_CLIENT_SECRET"],
        "refresh_token": os.environ["YT_REFRESH_TOKEN"],
        "grant_type": "refresh_token",
    }).encode()
    _, tok = call(urllib.request.Request("https://oauth2.googleapis.com/token", data=form))
    auth = {"Authorization": f"Bearer {tok['access_token']}"}

    # Nunca subir a otra cuenta (p. ej. la personal)
    _, ch = call(urllib.request.Request(
        "https://www.googleapis.com/youtube/v3/channels?part=id&mine=true", headers=auth))
    if [c["id"] for c in ch.get("items", [])] != [CHANNEL_ID]:
        sys.exit("ERROR: el token no es del canal Luna en Pánico (UCDssxtaqOIDadQCc0dzT8sg). No se sube nada.")

    items = man if isinstance(man, list) else [man]
    existing = {}
    if isinstance(man, list):
        up = ch_up = None
        _, c2 = call(urllib.request.Request(
            "https://www.googleapis.com/youtube/v3/channels?part=contentDetails&mine=true", headers=auth))
        up = c2["items"][0]["contentDetails"]["relatedPlaylists"]["uploads"]
        _, pl = call(urllib.request.Request(
            f"https://www.googleapis.com/youtube/v3/playlistItems?part=snippet&maxResults=50&playlistId={up}", headers=auth))
        ids = [i["snippet"]["resourceId"]["videoId"] for i in pl.get("items", [])]
        if ids:
            _, vs = call(urllib.request.Request(
                "https://www.googleapis.com/youtube/v3/videos?part=snippet,status&id=" + ",".join(ids), headers=auth))
            for v in vs.get("items", []):
                existing[v["snippet"]["title"].strip()] = (v["id"], v["status"].get("publishAt"))
    taken = set()
    for v in existing.values():
        if v[1]: taken.add(v[1][:16])
    now = dt.datetime.now(dt.timezone.utc)
    for m in items:
        print("----", m["title"])
        if m["title"].strip() in existing:
            vid, pa = existing[m["title"].strip()]
            print(f"YA EXISTE (no se sube): https://youtube.com/shorts/{vid} | publishAt: {pa}")
            continue
        if m.get("publishAt"):
            t = dt.datetime.fromisoformat(m["publishAt"].replace("Z", "+00:00"))
            moved = False
            while t < now + dt.timedelta(minutes=15) or t.strftime("%Y-%m-%dT%H:%M") in taken:
                t = t + dt.timedelta(minutes=30)
                t = t.replace(minute=0 if t.minute < 30 else 30, second=0, microsecond=0)
                moved = True
            m["publishAt"] = t.strftime("%Y-%m-%dT%H:%M:%SZ")
            if moved: print("hora movida a", m["publishAt"], "(UTC)")
            taken.add(m["publishAt"][:16])
        try:
            upload(m, auth)
        except SystemExit as e:
            print(e)

def upload(m, auth):
    status = {"privacyStatus": "public", "selfDeclaredMadeForKids": False,
              "containsSyntheticMedia": True}
    if m.get("publishAt"):  # programado: privado hasta publishAt
        status.update(privacyStatus="private", publishAt=m["publishAt"])
    body = json.dumps({
        "snippet": {"title": m["title"], "description": m["description"],
                    "tags": m.get("tags", []), "categoryId": "20",
                    "defaultLanguage": "es"},
        "status": status,
    }).encode()
    if m.get("video_url"):  # vídeo externo indicado por el usuario: se descarga en el runner
        with urllib.request.urlopen(urllib.request.Request(m["video_url"], headers={"User-Agent": "Mozilla/5.0"}), timeout=300) as r:
            data = r.read()
        if data[4:8] != b"ftyp":
            sys.exit(f"ERROR: lo descargado de video_url no es un MP4 ({len(data)} bytes)")
    else:
        with open(m["video"], "rb") as f:
            data = f.read()
    headers, _ = call(urllib.request.Request(
        "https://www.googleapis.com/upload/youtube/v3/videos?uploadType=resumable&part=snippet,status",
        data=body, headers={**auth, "Content-Type": "application/json; charset=UTF-8",
                            "X-Upload-Content-Type": "video/mp4",
                            "X-Upload-Content-Length": str(len(data))}))
    _, res = call(urllib.request.Request(
        headers["Location"], data=data, method="PUT",
        headers={**auth, "Content-Type": "video/mp4"}))
    st = res.get("status", {})
    print(f"SUBIDO https://youtube.com/shorts/{res['id']}")
    print("privacidad:", st.get("privacyStatus"), "| publishAt:", st.get("publishAt"),
          "| contenido sintético:", st.get("containsSyntheticMedia"))


if __name__ == "__main__":
    main(sys.argv[1])

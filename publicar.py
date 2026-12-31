"""publicar.txt diz o que fazer:
'NN publico'          = envia videos/NN/filme.mp4 e publica na hora
'NN AAAA-MM-DDTHH:MM' = envia e agenda a estreia (hora de Brasilia)
'trocar NN AAAA-MM-DDTHH:MM' = envia a versao nova de um filme ainda NAO publicado, agenda e tira o agendamento da antiga (id_antigo)
'ver ID'              = mostra a situacao do video
'descrever NN NN ...'  = troca titulo, descricao e tags dos videos ja enviados pelos de video.json
'playlist NN NN ...'   = poe os videos ja enviados na playlist da temporada (cria se nao existir)
TRAVAS: so no canal certo; nunca envia um filme que ja tem id ou cujo titulo ja esta no canal."""
import datetime as dt, json, os
from canal import certo

TEMPORADA = ("Season 1: The Eye", "7 sci-fi horror microfilms. 7 strangers. One black sun.\n\nEvery story stands alone. Together, they answer one question: who is watching?\n\nReality is not what it seems.")

def entrar():
    from google.oauth2.credentials import Credentials
    from googleapiclient.discovery import build
    e = {k: os.environ[k].strip() for k in ("YT_CLIENT_ID", "YT_CLIENT_SECRET", "YT_REFRESH_TOKEN")}
    yt = build("youtube", "v3", credentials=Credentials(None, refresh_token=e["YT_REFRESH_TOKEN"], client_id=e["YT_CLIENT_ID"], client_secret=e["YT_CLIENT_SECRET"], token_uri="https://oauth2.googleapis.com/token"))
    c = yt.channels().list(part="snippet,contentDetails", mine=True).execute().get("items", [])
    if not c or not certo(c[0]): raise SystemExit("A chave nao abre o Black Sun 777. Nada foi feito.")
    return yt, c[0]

def ver(yt, canal, vid):
    i = yt.videos().list(part="snippet,status,contentDetails,statistics", id=vid).execute().get("items", [])
    if not i or i[0]["snippet"]["channelId"] != canal["id"]: raise SystemExit("Video nao encontrado neste canal.")
    v = i[0]; print("VIDEO", vid, "|", v["status"]["privacyStatus"], v["status"]["uploadStatus"], "|", v["status"].get("publishAt", "sem agendamento"), "|", v["contentDetails"].get("duration"), "|", v.get("statistics", {}).get("viewCount"), "views |", v["snippet"]["title"])

def ja_enviado(yt, canal, titulo):
    from googleapiclient.errors import HttpError
    try: r = yt.playlistItems().list(part="snippet", playlistId=canal["contentDetails"]["relatedPlaylists"]["uploads"], maxResults=50).execute()
    except HttpError as x:
        if x.resp.status == 404: return False   # canal ainda sem nenhum video
        raise
    return any(i["snippet"]["title"] == titulo for i in r.get("items", []))

def main():
    o = open("publicar.txt").read().split(); yt, canal = entrar()
    if o[0] == "ver": ver(yt, canal, o[1]); return
    if o[0] == "playlist":
        import time
        ps = yt.playlists().list(part="snippet", mine=True, maxResults=50).execute().get("items", [])
        p = next((x["id"] for x in ps if x["snippet"]["title"] == TEMPORADA[0]), None)
        if not p:
            p = yt.playlists().insert(part="snippet,status", body={"snippet": {"title": TEMPORADA[0], "description": TEMPORADA[1], "defaultLanguage": "en"}, "status": {"privacyStatus": "public"}}).execute()["id"]; time.sleep(8)
        for nn in o[1:]:
            vid = json.load(open(f"videos/{nn}/video.json"))["id"]
            if yt.playlistItems().list(part="id", playlistId=p, videoId=vid).execute(num_retries=3).get("items"): print("PLAYLIST", nn, "ja estava"); continue
            yt.playlistItems().insert(part="snippet", body={"snippet": {"playlistId": p, "resourceId": {"kind": "youtube#video", "videoId": vid}}}).execute(num_retries=3); print("PLAYLIST", nn, "ok"); time.sleep(3)
        print("PLAYLIST https://www.youtube.com/playlist?list=" + p); return
    if o[0] == "descrever":
        for nn in o[1:]:
            v = json.load(open(f"videos/{nn}/video.json")); i = yt.videos().list(part="snippet", id=v["id"]).execute()["items"][0]["snippet"]
            if i["channelId"] != canal["id"]: raise SystemExit("Video de outro canal. Nada foi feito.")
            yt.videos().update(part="snippet", body={"id": v["id"], "snippet": {"title": v["titulo"], "description": v["descricao"], "tags": v["tags"], "categoryId": i["categoryId"], "defaultLanguage": "en", "defaultAudioLanguage": "en"}}).execute()
            d = yt.videos().list(part="snippet", id=v["id"]).execute()["items"][0]["snippet"]["description"]
            print("DESCRICAO", nn, "ok" if "@blacksunstudio777" in d else "NAO MUDOU"); ver(yt, canal, v["id"])
        return
    antigo = None
    if o[0] == "trocar":
        o = o[1:]; v = json.load(open(f"videos/{o[0]}/video.json"))
        if len(o) != 2 or not v.get("id_antigo") or v.get("id") != v["id_antigo"]: raise SystemExit("Troca ja feita ou sem id_antigo. Nada foi feito.")
        antigo = yt.videos().list(part="snippet,status", id=v["id_antigo"]).execute().get("items", [])
        if not antigo or antigo[0]["snippet"]["channelId"] != canal["id"] or antigo[0]["status"]["privacyStatus"] != "private": raise SystemExit("O antigo nao esta privado neste canal. Nada foi feito.")
        antigo = antigo[0]
        if antigo["snippet"]["title"] != v["titulo"]: raise SystemExit("Troca ja feita. Nada foi feito.")
        if o[1] == "publico": raise SystemExit("Troca so com horario. Nada foi feito.")
    nn, modo = o[:2]; v = json.load(open(f"videos/{nn}/video.json"))
    if antigo: pass
    elif v.get("id") or ja_enviado(yt, canal, v["titulo"]): raise SystemExit("Este filme ja foi enviado. Nada foi feito.")
    st = {"privacyStatus": "public"}
    if modo != "publico":
        try: q = dt.datetime.fromisoformat(modo).replace(tzinfo=dt.timezone(dt.timedelta(hours=-3)))
        except ValueError: raise SystemExit("Ordem desconhecida. Nada foi feito.")
        if q < dt.datetime.now(dt.timezone.utc)+dt.timedelta(minutes=20): raise SystemExit("Horario ja passou ou esta perto demais. Nada foi feito.")
        st = {"privacyStatus": "private", "publishAt": q.isoformat()}
    from googleapiclient.http import MediaFileUpload as M
    q = yt.videos().insert(part="snippet,status", body={"snippet": {"title": v["titulo"], "description": v["descricao"], "tags": v["tags"], "categoryId": "1", "defaultLanguage": "en", "defaultAudioLanguage": "en"},
        "status": {**st, "selfDeclaredMadeForKids": False, "containsSyntheticMedia": True}}, media_body=M(f"videos/{nn}/filme.mp4", mimetype="video/mp4", chunksize=16 << 20, resumable=True))
    r = None
    while r is None: _, r = q.next_chunk(num_retries=8)
    print("ENVIADO:", r["id"], f"https://youtube.com/shorts/{r['id']}", flush=True); ver(yt, canal, r["id"])
    if antigo:
        a = antigo["id"]; sn = antigo["snippet"]
        yt.videos().update(part="snippet,status", body={"id": a, "snippet": {"title": sn["title"][:80] + " (old version)", "description": sn["description"], "tags": sn.get("tags", []), "categoryId": sn["categoryId"]},
            "status": {"privacyStatus": "private", "selfDeclaredMadeForKids": False, "containsSyntheticMedia": True}}).execute(num_retries=5)
        ver(yt, canal, a)
        for p in yt.playlists().list(part="snippet", mine=True, maxResults=50).execute().get("items", []):
            if p["snippet"]["title"] != TEMPORADA[0]: continue
            for i in yt.playlistItems().list(part="id", playlistId=p["id"], videoId=a).execute().get("items", []): yt.playlistItems().delete(id=i["id"]).execute(); print("ANTIGO fora da playlist")

if __name__ == "__main__": main()

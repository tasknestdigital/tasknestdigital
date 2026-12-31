#!/usr/bin/env python3
"""
TaskNest QR Print — Windows Print Agent
=======================================
Shop ke Windows PC par chalega. Customer ke print job aate hi
file download karke default printer se auto-print karega, phir file delete.

Setup (shop PC par ek baar):
  1. Python install karein: https://www.python.org/downloads/
     (install karte samay "Add Python to PATH" par tick karein)
  2. SumatraPDF install karein (PDF auto-print ke liye, free):
     https://www.sumatrapdfreader.org/download-free-pdf-viewer
  3. Neeche CONFIG me apni shop detail bharein.
  4. Chalayein:  python tasknest_print_agent.py

Abhi ke version me agent ek FOLDER watch karta hai:
  - Dashboard se download ki gayi file us folder me dalte hi auto-print ho jayegi.
  - Firebase backend judne ke baad yahi agent seedha cloud se job uthayega
    (FIREBASE_URL bharne par polling chalu ho jayegi).
"""
import os, time, glob, subprocess, sys, json, urllib.request

CONFIG = {
    "shop_name": "TaskNest",
    "watch_folder": os.path.join(os.path.expanduser("~"), "TaskNestPrint"),
    "printer_name": "",          # khali = Windows ka default printer
    "sumatra_path": r"C:\Program Files\SumatraPDF\SumatraPDF.exe",
    "firebase_url": "",          # jaise https://tasknest-print-default-rtdb.firebaseio.com
    "shop_id": "",               # Firebase me shop ka ID
    "poll_seconds": 5,
    "delete_after_print": True,
}

def print_file(path):
    ext = os.path.splitext(path)[1].lower()
    printer = CONFIG["printer_name"]
    try:
        if ext == ".pdf" and os.path.exists(CONFIG["sumatra_path"]):
            cmd = [CONFIG["sumatra_path"], "-print-to-default" if not printer else "-print-to",
                   "-silent", path] if not printer else \
                  [CONFIG["sumatra_path"], "-print-to", printer, "-silent", path]
            subprocess.run(cmd, check=True, timeout=120)
        elif ext in (".jpg", ".jpeg", ".png", ".bmp"):
            # Windows photo print
            cmd = ["mspaint", "/pt", path] + ([printer] if printer else [])
            subprocess.run(cmd, check=True, timeout=120)
        elif os.name == "nt":
            os.startfile(path, "print")  # Windows default print handler
        else:
            subprocess.run(["lp", path], check=True, timeout=120)
        print(f"[OK] Print ho gaya: {os.path.basename(path)}")
        return True
    except Exception as e:
        print(f"[ERROR] Print nahi hua {path}: {e}")
        return False

def watch_folder():
    folder = CONFIG["watch_folder"]
    os.makedirs(folder, exist_ok=True)
    print(f"{CONFIG['shop_name']} Print Agent chalu hai.")
    print(f"Folder watch ho raha hai: {folder}")
    print("Is folder me PDF/photo dalte hi auto-print hoga. Band karne ke liye Ctrl+C.")
    seen = set()
    while True:
        for path in glob.glob(os.path.join(folder, "*")):
            if path in seen or not os.path.isfile(path):
                continue
            seen.add(path)
            time.sleep(1)  # file poori copy hone dein
            if print_file(path) and CONFIG["delete_after_print"]:
                try:
                    os.remove(path)
                    print("[OK] File delete ho gayi (privacy).")
                except OSError:
                    pass
        time.sleep(2)

def poll_firebase():
    """Firebase Realtime Database se naye job uthakar print karein."""
    base = CONFIG["firebase_url"].rstrip("/")
    shop = CONFIG["shop_id"]
    print(f"Cloud mode: shop '{shop}' ke job check ho rahe hain…")
    while True:
        try:
            url = f"{base}/shops/{shop}/jobs.json?orderBy=\"status\"&equalTo=\"pending\""
            with urllib.request.urlopen(url, timeout=15) as r:
                jobs = json.loads(r.read() or b"null") or {}
            for job_id, job in jobs.items():
                print(f"Naya job: {job.get('fileName')} — {job.get('copies',1)} copy, {job.get('color','bw')}")
                # File download (Firebase Storage URL job me hoga)
                tmp = os.path.join(CONFIG["watch_folder"], job.get("fileName", job_id + ".pdf"))
                urllib.request.urlretrieve(job["fileUrl"], tmp)
                ok = print_file(tmp)
                # Status update
                status = "printed" if ok else "failed"
                req = urllib.request.Request(
                    f"{base}/shops/{shop}/jobs/{job_id}/status.json",
                    data=json.dumps(status).encode(), method="PUT")
                urllib.request.urlopen(req, timeout=15)
                if ok and CONFIG["delete_after_print"] and os.path.exists(tmp):
                    os.remove(tmp)
        except Exception as e:
            print(f"[WARN] Cloud check me dikkat: {e}")
        time.sleep(CONFIG["poll_seconds"])

if __name__ == "__main__":
    os.makedirs(CONFIG["watch_folder"], exist_ok=True)
    try:
        if CONFIG["firebase_url"] and CONFIG["shop_id"]:
            poll_firebase()
        else:
            watch_folder()
    except KeyboardInterrupt:
        print("\nAgent band ho gaya.")

#!/usr/bin/env python3
"""Back up and upload named public_html files to the sherwood116.com host over FTPS.

Usage:
  python3 deploy_ftp.py backup head.php .htaccess        # save live copies only
  python3 deploy_ftp.py upload head.php tree_recycling/index.html --yes

Paths are relative to public_html. An upload always saves the live copy of
each file to live-backup-<time>/ first. To roll back, upload from that folder:
  python3 deploy_ftp.py upload --from live-backup-<time> head.php --yes

Login comes from .ftp.env next to this script (gitignored, chmod 600):
  FTP_HOST=ftp.sherwood116.com
  FTP_USER=...
  FTP_PASSWORD=...
"""
import argparse
import datetime
import ftplib
import io
import pathlib
import ssl
import sys

HERE = pathlib.Path(__file__).resolve().parent


def load_env():
    env = {}
    for line in (HERE / ".ftp.env").read_text().splitlines():
        if "=" in line and not line.lstrip().startswith("#"):
            k, v = line.split("=", 1)
            env[k.strip()] = v.strip()
    return env


def connect(env):
    ctx = ssl.create_default_context()
    # The host serves a *.exacthosting.com certificate. The chain is still
    # verified; only the name check is off.
    ctx.check_hostname = False
    ftp = ftplib.FTP_TLS(env["FTP_HOST"], context=ctx, timeout=30)
    ftp.login(env["FTP_USER"], env["FTP_PASSWORD"])
    ftp.prot_p()
    return ftp


def fetch(ftp, path):
    buf = io.BytesIO()
    try:
        ftp.retrbinary(f"RETR {path}", buf.write)
    except ftplib.error_perm:
        return None  # file does not exist on the host yet
    return buf.getvalue()


def backup(ftp, files):
    out = HERE / ("live-backup-" + datetime.datetime.now().strftime("%Y%m%d-%H%M%S"))
    for f in files:
        data = fetch(ftp, f)
        if data is None:
            print(f"  {f}: not on host, nothing to back up")
            continue
        dest = out / f
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_bytes(data)
        print(f"  {f}: saved {len(data)} bytes")
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("action", choices=["backup", "upload"])
    ap.add_argument("files", nargs="+")
    ap.add_argument("--from", dest="src", default="public_html")
    ap.add_argument("--yes", action="store_true", help="required for upload")
    args = ap.parse_args()

    src = HERE / args.src
    if args.action == "upload":
        missing = [f for f in args.files if not (src / f).is_file()]
        if missing:
            print(f"not found in {src}: {missing}")
            return 1
        if not args.yes:
            print("upload changes the live site; run it again with --yes")
            return 1

    ftp = connect(load_env())
    print(f"backup to {backup(ftp, args.files)}")
    if args.action == "upload":
        for f in args.files:
            with open(src / f, "rb") as fh:
                ftp.storbinary(f"STOR {f}", fh)
            print(f"  uploaded {f}")
    ftp.quit()
    return 0


if __name__ == "__main__":
    sys.exit(main())

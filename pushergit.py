import os
import subprocess
import sys
import urllib.parse
import urllib.request
import json

ASCII_BANNER = r"""
  ____               _                   ____ _ _     _             ____  _ _       
 |  _ \ _   _ ___| |__   ___ _ __   / ___(_) |_  | |__  _   _    / ___|(_) | ___  
 | |_) | | | / __| '_ \ / _ \ '__| | |  _| | __| | '_ \| | | |   \___ \| | |/ _ \ 
 |  __/| |_| \__ \ | | |  __/ |    | |_| | | |_  | |_) | |_| |    ___) | | | (_) |
 |_|    \__,_|___/_| |_|\___|_|     \____|_|\__| |_.__/ \__, |   |____/|_|_|\___/ 
                                                        |___/                     
"""

def run_cmd(command, env=None):
    return subprocess.run(
        command,
        shell=True,
        text=True,
        capture_output=True,
        env=env if env else os.environ.copy()
    )

def get_repos(token):
    url = "https://api.github.com/user/repos?per_page=100&type=all&sort=updated"
    headers = {
        "Authorization": f"Bearer {token}",
        "Accept": "application/vnd.github+json",
        "User-Agent": "Pusher-Git-By-Silo"
    }
    req = urllib.request.Request(url, headers=headers)
    try:
        with urllib.request.urlopen(req) as resp:
            if resp.status == 200:
                return [r["name"] for r in json.loads(resp.read().decode())]
    except Exception as e:
        print(f"\n[!] Gagal mengambil repo: {e}")
        return []
    return []

def main():
    print(ASCII_BANNER)
    print("=" * 60)
    print("          Pusher Git by Silo (Identity & Push Fix)")
    print("=" * 60)

    if run_cmd("git --version").returncode != 0:
        print("\n[!] Git belum terpasang di sistem.")
        sys.exit(1)

    username = input("\nMasukkan Username GitHub : ").strip()
    token = input("Masukkan GitHub Token (PAT): ").strip()
    email = input("Masukkan Email GitHub (opsional, enter jika default): ").strip()

    if not username or not token:
        print("[!] Username dan Token wajib diisi.")
        sys.exit(1)

    # Email default noreply GitHub jika tidak diisi agar author sesuai username
    if not email:
        email = f"{username}@users.noreply.github.com"

    print("\n[*] Mengambil daftar repository...")
    repos = get_repos(token)
    if not repos:
        print("[!] Token tidak valid atau tidak memiliki akses repo.")
        sys.exit(1)

    print("\nPilih repository:")
    for idx, name in enumerate(repos, 1):
        print(f"[{idx}] {name}")

    try:
        pilihan = int(input("\nKetik nomor repo: ").strip())
        if pilihan < 1 or pilihan > len(repos):
            print("[!] Nomor di luar daftar.")
            sys.exit(1)
        target_repo = repos[pilihan - 1]
    except ValueError:
        print("[!] Input harus berupa angka.")
        sys.exit(1)

    commit_msg = input("\nPesan commit baru: ").strip()
    if not commit_msg:
        commit_msg = "Update via Pusher Git by Silo"

    # Inisialisasi git jika belum ada
    if not os.path.exists(".git"):
        run_cmd("git init")

    # Paksa ubah Author / Identitas di git lokal agar TIDAK nempel akun lama
    run_cmd(f'git config --local user.name "{username}"')
    run_cmd(f'git config --local user.email "{email}"')

    run_cmd("git branch -M main")
    run_cmd("git add .")

    # Cek apakah ada perubahan file yang belum di-commit
    status = run_cmd("git status --porcelain").stdout.strip()
    if status:
        # Jika ada file baru/berubah, buat commit baru dengan identitas user saat ini
        run_cmd(f'git commit -m "{commit_msg}"')
    else:
        # Jika tidak ada file baru dan commit lama masih ada nama user lain, timpa identitas commit terakhir
        print("[*] Menimpa author commit terakhir ke identitas akun baru...")
        run_cmd(f'git commit --amend --author="{username} <{email}>" -m "{commit_msg}"')

    # Environment steril untuk bypass Credential Manager
    isolated_env = os.environ.copy()
    isolated_env["GIT_TERMINAL_PROMPT"] = "0"
    isolated_env["GIT_ASKPASS"] = "echo"
    isolated_env["GCM_INTERACTIVE"] = "never"

    safe_token = urllib.parse.quote(token, safe="")
    target_push_url = f"https://{username}:{safe_token}@github.com/{username}/{target_repo}.git"

    print(f"\n[*] Melakukan force-push ke {target_repo}...")
    
    # Push commit dengan identitas baru
    cmd = f'git -c credential.helper= push "{target_push_url}" HEAD:main --force'
    result = run_cmd(cmd, env=isolated_env)

    # Set URL bersih di origin
    clean_url = f"https://github.com/{username}/{target_repo}.git"
    run_cmd("git remote remove origin")
    run_cmd(f"git remote add origin {clean_url}")

    if result.returncode == 0:
        print("\n" + "=" * 60)
        print(" [✓] BERHASIL DIPUSH!")
        print(f" Author commit sekarang: {username} <{email}>")
        print("=" * 60)
    else:
        print("\n" + "=" * 60)
        print(" [!] Gagal push:")
        err_msg = result.stderr.replace(safe_token, "******")
        print(err_msg.strip() or result.stdout.strip())
        print("=" * 60)

if __name__ == "__main__":
    main()
#!/usr/bin/env python3
import os, sys, random, string, requests, time, socket
R='\033[91m'; G='\033[92m'; Y='\033[93m'; C='\033[96m'; N='\033[0m'

HOMOGRAPH_MAP = {
    'a':['а','α','ɑ','à','á','â','ä','å','ą'], 'b':['Ь','ʙ','ḃ','ḅ','ɓ'],
    'c':['ϲ','с','ƈ','č','ć','ç','ɕ'], 'd':['ԁ','ɗ','ď','đ','ḋ','ḍ','ɖ'],
    'e':['е','є','ẹ','ė','ē','ĕ','ě','ȅ','ǝ'], 'f':['ғ','ḟ','Ƒ','ƒ'],
    'g':['ɡ','ɢ','ġ','ğ','ǧ','ḡ','ɠ'], 'h':['һ','н','ħ','ĥ','ȟ','ɦ','ʜ','ḣ','ḥ'],
    'i':['і','ι','ɪ','ì','í','î','ï','ĩ','ī','į','ǐ','ɨ'], 'j':['ј','ʝ','ĵ','ɉ'],
    'k':['κ','к','ķ','ǩ','ḱ','ḳ','ḵ','қ'], 'l':['ӏ','ι','ł','ľ','ļ','ḷ','ḹ','ɫ','ɭ'],
    'm':['м','ṃ','ṁ','ṅ','ɱ'], 'n':['п','η','ñ','ń','ņ','ň','ŋ','ṇ','ṅ','ṉ','ɲ'],
    'o':['ο','о','σ','ó','ò','ô','õ','ö','ő','ơ','ǒ','ȍ','ɵ','ǫ'], 'p':['р','ρ','ṗ','ṕ','ɸ'],
    'q':['ԛ','Ԛ','ʠ'], 'r':['г','ŕ','ŗ','ř','ȑ','ȓ','ɍ','ṙ','ṛ','ṝ','ṟ','ʀ'],
    's':['ѕ','ș','š','ŝ','ş','ś','ȿ','ṡ','ṣ','ṥ','ṧ','ṩ','ʂ'], 't':['т','ţ','ť','ŧ','ț','ȶ','ṫ','ṭ','ṯ','ṱ','ʇ'],
    'u':['υ','ս','ú','ù','û','ü','ũ','ū','ų','ư','ǔ','ȕ','ȗ','ɯ','ṳ','ṵ','ṷ','ṹ','μ'],
    'v':['ν','ṿ','ṽ','ʋ','ʌ'], 'w':['ѡ','ŵ','ẁ','ẃ','ẅ','ẇ','ẉ','ω'],
    'x':['х','ẋ','ẍ','χ','×'], 'y':['у','ý','ù','ŷ','ÿ','ȳ','ỳ','ỵ','ỷ','ỹ','ʏ'],
    'z':['ż','ž','ź','ƶ','ẓ','ẕ','ʐ','ʑ']
}

def gen_homograph(t):
    return ''.join(random.choice(HOMOGRAPH_MAP.get(c, [c])) for c in t.lower())

def get_codespace_url():
    cs = os.environ.get('CODESPACE_NAME', '')
    return f"https://{cs}-8080.preview.app.github.dev" if cs else None

def get_ip():
    try: return requests.get('https://api.ipify.org').text
    except: return None

def banner():
    os.system('clear')
    print(f"""{R}
╔══════════════════════════════════════════════════╗
║        GHOST TRACK v7.0 - LINK GENERATOR       ║
║        50+ DATA - ZERO CLICK                   ║
║        BY: @Rvpa_jomok                         ║
╚══════════════════════════════════════════════════╝{N}
""")

def main():
    banner()
    print(f"{C}[!] Pilih mode server:{N}")
    print(f"{C}  1. Codespaces (otomatis){N}")
    print(f"{C}  2. Public IP{N}")
    print(f"{C}  3. Custom URL{N}")
    ch = input(f"{Y}[?] Pilih (1-3): {N}").strip()
    
    if ch == '1':
        url = get_codespace_url()
        if not url:
            ip = get_ip()
            url = f"http://{ip}:8080" if ip else None
    elif ch == '2':
        ip = get_ip()
        url = f"http://{ip}:8080" if ip else None
    else:
        url = input(f"{Y}[?] URL server: {N}").strip()
    
    if not url:
        print(f"{R}[-] URL not found!{N}")
        return
    
    print(f"{G}[+] Server: {url}{N}")
    
    target = input(f"{Y}\n[?] Nomor target (628xxx): {N}").strip()
    if len(target) < 10:
        print(f"{R}[-] Invalid!{N}")
        return
    
    domain = input(f"{Y}[?] Domain (google/nasa): {N}").strip() or 'google'
    
    print(f"{C}\n[!] Ekstensi:{N}")
    print(f"{C}  1.com  2.co.id  3.go.id  4.gov  5.net  6.org  7.Custom{N}")
    e = input(f"{Y}[?] Pilih (1-7): {N}").strip()
    ext = {'1':'com','2':'co.id','3':'go.id','4':'gov','5':'net','6':'org'}.get(e, input('Ekstensi: ') if e=='7' else 'com')
    
    homo_domain = gen_homograph(domain)
    link = f"https://{homo_domain}.{ext}"
    link += random.choice(['/home','/dashboard','/login','/settings','/profile','/admin','/api/v1','/auth','/verify','/confirm','/payment'])
    link += '?' + random.choice(['id','ref','token','session','page']) + '=' + ''.join(random.choices(string.ascii_letters+string.digits, k=8))
    
    wa_link = f"https://wa.me/{target}?text={link}"
    
    print(f"\n{G}╔══════════════════════════════════════════════════╗{N}")
    print(f"{G}║  🔗 HOMOGRAPH LINK GENERATED!                   ║{N}")
    print(f"{G}╚══════════════════════════════════════════════════╝{N}")
    print(f"{C}  📱 Target  : {target}{N}")
    print(f"{C}  🌐 Domain  : {homo_domain}{N}")
    print(f"{C}  📁 Ext     : {ext}{N}")
    print(f"{C}  🔗 Link    : {link}{N}")
    print(f"{C}  💬 WA      : {wa_link}{N}")
    print(f"{C}  🖥️  Server  : {url}{N}")
    print(f"\n{Y}  ⚠️  Kirim link ini ke target!{N}")
    print(f"{Y}  ⚠️  Target akan melihat 404 Google{N}")
    print(f"{Y}  ⚠️  50+ DATA akan muncul di terminal + Telegram{N}")
    print(f"{G}╚══════════════════════════════════════════════════╝{N}")
    
    with open('links.txt', 'a') as f:
        f.write(f"{time.strftime('%Y-%m-%d %H:%M:%S')} | {target} | {link}\n")
    print(f"\n{G}[+] Saved to links.txt{N}")

if __name__ == "__main__":
    main()

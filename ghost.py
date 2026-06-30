#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import os, sys, random, string, requests, time, socket

R = '\033[91m'
G = '\033[92m'
Y = '\033[93m'
C = '\033[96m'
N = '\033[0m'

# ============================================
# HOMOGRAPH SUPER MIRIP - MULTI LAYER
# ============================================
HOMOGRAPH_MAP = {
    # Huruf kecil - paling mirip
    'a': ['а', 'α', 'ɑ', 'а', 'à', 'á', 'â', 'ã', 'ä', 'å', 'ą', 'ǎ'],
    'b': ['Ь', 'ʙ', 'ḃ', 'ḅ', 'ḇ', 'ƀ', 'ɓ', 'Ь'],
    'c': ['ϲ', 'с', 'ƈ', 'ċ', 'č', 'ć', 'ç', 'ɕ', 'ϲ'],
    'd': ['ԁ', 'ɗ', 'ď', 'đ', 'ḋ', 'ḍ', 'ḏ', 'ḑ', 'ɖ', 'ԁ'],
    'e': ['е', 'є', 'ẹ', 'ė', 'ē', 'ĕ', 'ě', 'ȅ', 'ȇ', 'ḗ', 'ḙ', 'ḛ', 'ǝ', 'е'],
    'f': ['ғ', 'ḟ', 'Ƒ', 'ƒ', 'ғ'],
    'g': ['ɡ', 'ɢ', 'ġ', 'ğ', 'ģ', 'ǧ', 'ḡ', 'ɠ', 'ɡ'],
    'h': ['һ', 'н', 'ħ', 'ĥ', 'ȟ', 'ɦ', 'ʜ', 'ḣ', 'ḥ', 'ḧ', 'ḩ', 'һ'],
    'i': ['і', 'ι', 'ɪ', 'ì', 'í', 'î', 'ï', 'ĩ', 'ī', 'į', 'ǐ', 'ȉ', 'ȋ', 'ɨ', 'і'],
    'j': ['ј', 'ʝ', 'ĵ', 'ɉ', 'ǰ', 'ј'],
    'k': ['κ', 'к', 'ķ', 'ĸ', 'ǩ', 'ḱ', 'ḳ', 'ḵ', 'Ƙ', 'қ', 'κ'],
    'l': ['ӏ', 'ι', 'ł', 'ľ', 'ļ', 'ŀ', 'ḷ', 'ḹ', 'ḻ', 'ḽ', 'ɫ', 'Ɩ', 'ɭ', 'ӏ'],
    'm': ['м', 'ṃ', 'ṁ', 'ṃ', 'ṅ', 'ɱ', 'Ɯ', 'м'],
    'n': ['п', 'η', 'ñ', 'ń', 'ņ', 'ň', 'ŉ', 'ŋ', 'ṇ', 'ṅ', 'ṉ', 'ṋ', 'Ɲ', 'ɲ', 'п'],
    'o': ['ο', 'о', 'σ', 'ó', 'ò', 'ô', 'õ', 'ö', 'ő', 'ơ', 'ǒ', 'ȍ', 'ȏ', 'ɵ', 'ơ', 'ǫ', 'ο'],
    'p': ['р', 'ρ', 'ṗ', 'ṕ', 'ƿ', 'ƥ', 'ɸ', 'р'],
    'q': ['ԛ', 'Ԛ', 'ʠ', 'ԛ'],
    'r': ['г', 'ŕ', 'ŗ', 'ř', 'ȑ', 'ȓ', 'ɍ', 'ṙ', 'ṛ', 'ṝ', 'ṟ', 'Ʀ', 'ʀ', 'г'],
    's': ['ѕ', 'ș', 'š', 'ŝ', 'ş', 'ś', 'ȿ', 'ṡ', 'ṣ', 'ṥ', 'ṧ', 'ṩ', 'ƪ', 'ʂ', 'ѕ'],
    't': ['т', 'ţ', 'ť', 'ŧ', 'ț', 'ȶ', 'ṫ', 'ṭ', 'ṯ', 'ṱ', 'ƫ', 'ƭ', 'ʇ', 'т'],
    'u': ['υ', 'ս', 'ú', 'ù', 'û', 'ü', 'ũ', 'ū', 'ų', 'ư', 'ǔ', 'ȕ', 'ȗ', 'ɯ', 'ṳ', 'ṵ', 'ṷ', 'ṹ', 'μ', 'υ'],
    'v': ['ν', 'ṿ', 'ṽ', 'ʋ', 'ʌ', 'ν'],
    'w': ['ѡ', 'ŵ', 'ẁ', 'ẃ', 'ẅ', 'ẇ', 'ẉ', 'ω', 'ѡ'],
    'x': ['х', 'ẋ', 'ẍ', 'χ', '×', 'х'],
    'y': ['у', 'ý', 'ù', 'ŷ', 'ÿ', 'ȳ', 'ỳ', 'ỵ', 'ỷ', 'ỹ', 'ʏ', 'ɏ', 'у'],
    'z': ['ż', 'ž', 'ź', 'ƶ', 'ẓ', 'ẕ', 'ʐ', 'ʑ', 'ƺ'],
}

# ============================================
# HOMOGRAPH UNTUK EXTENSION (SUPER MIRIP)
# ============================================
EXT_HOMOGRAPH = {
    'com': ['ϲοｍ', 'сοｍ', 'ｃｏｍ', 'ϲⲟｍ', 'ᴄᴏᴍ', 'ｃօｍ', 'ⲥⲟⲙ', 'ɕօʍ', 'ᴄοᴍ', 'ｃσｍ'],
    'co.id': ['ｃｏ.ｉｄ', 'ϲο.іԁ', 'ᴄᴏ.ɪᴅ', 'ｃօ.іԁ', 'ｃσ.іԁ', 'ᴄο.іԁ'],
    'go.id': ['ｇｏ.ｉｄ', 'ɡο.іԁ', 'ɢο.ɪᴅ', 'ｇσ.іԁ', 'ɡσ.іԁ'],
    'gov': ['ɡον', 'ɢον', 'ｇｏｖ', 'ɡօν', 'ɢօν', 'ｇσν'],
    'net': ['ｎｅｔ', 'ɴᴇᴛ', 'ｎєｔ', 'пєｔ', 'ꪀꫀꪻ', 'ɴєᴛ'],
    'org': ['οｒɡ', 'ｏｒɡ', 'ᴏʀɢ', 'օʀɡ', 'σʀɡ', 'οʀɢ'],
    'id': ['ｉｄ', 'іԁ', 'ɪᴅ', 'іԁ', 'ｉԁ'],
    'my': ['ｍｙ', 'ⅿｙ', 'ⅿʏ', 'ｍʏ'],
    'jp': ['ｊｐ', 'јｐ', 'ϳｐ', 'ｊρ'],
    'uk': ['ｕｋ', 'սｋ', 'υｋ', 'ｕκ'],
    'au': ['ａｕ', 'αｕ', 'ａυ', 'ɑυ'],
    'sg': ['ｓｇ', 'ѕｇ', 'ｓɡ', 'ѕɡ'],
}

# ============================================
# BANNER
# ============================================
def banner():
    os.system('clear' if os.name == 'posix' else 'cls')
    print(f"""{R}
╔══════════════════════════════════════════════════╗
║        GHOST TRACK v7.1                         ║
║        HOMOGRAPH SUPER MIRIP                   ║
║        BY: @Rvpa_jomok                         ║
╚══════════════════════════════════════════════════╝{N}
""")

# ============================================
# GENERATE HOMOGRAPH SUPER MIRIP
# ============================================
def generate_homograph(text, level='high'):
    """Generate homograph dengan tingkat kemiripan tinggi"""
    result = []
    for char in text.lower():
        if char in HOMOGRAPH_MAP:
            # Pilih karakter yang paling mirip (prioritaskan Cyrillic/Greek)
            choices = HOMOGRAPH_MAP[char]
            # Prioritaskan yang paling umum dipake
            if level == 'high':
                # Pilih yang paling mirip secara visual
                if char == 'o':
                    result.append(random.choice(['ο', 'о', 'σ']))
                elif char == 'c':
                    result.append(random.choice(['ϲ', 'с']))
                elif char == 'a':
                    result.append(random.choice(['а', 'α']))
                elif char == 'e':
                    result.append(random.choice(['е', 'є']))
                elif char == 'p':
                    result.append(random.choice(['р', 'ρ']))
                elif char == 'x':
                    result.append(random.choice(['х', 'χ']))
                elif char == 'y':
                    result.append(random.choice(['у', 'υ']))
                elif char == 'i':
                    result.append(random.choice(['і', 'ι']))
                elif char == 'k':
                    result.append(random.choice(['κ', 'к']))
                elif char == 'm':
                    result.append(random.choice(['м', 'ṃ']))
                elif char == 'n':
                    result.append(random.choice(['п', 'η']))
                elif char == 'r':
                    result.append(random.choice(['г', 'ρ']))
                elif char == 's':
                    result.append(random.choice(['ѕ', 'ș']))
                elif char == 't':
                    result.append(random.choice(['т', 'ţ']))
                elif char == 'u':
                    result.append(random.choice(['υ', 'ս']))
                elif char == 'v':
                    result.append(random.choice(['ν', 'ṿ']))
                elif char == 'w':
                    result.append(random.choice(['ѡ', 'ω']))
                elif char == 'z':
                    result.append(random.choice(['ż', 'ž']))
                else:
                    result.append(random.choice(choices))
            else:
                result.append(random.choice(choices))
        else:
            result.append(char)
    return ''.join(result)

# ============================================
# GENERATE EXTENSION HOMOGRAPH
# ============================================
def generate_ext_homograph(ext):
    """Generate homograph untuk extension domain"""
    # Cek di EXT_HOMOGRAPH dulu
    for key, values in EXT_HOMOGRAPH.items():
        if ext.lower() == key:
            return random.choice(values)
    
    # Kalo gak ada, generate manual
    parts = ext.split('.')
    result = []
    for part in parts:
        if part in EXT_HOMOGRAPH:
            result.append(random.choice(EXT_HOMOGRAPH[part]))
        else:
            result.append(generate_homograph(part))
    return '.'.join(result)

# ============================================
# GET CODESPACE URL
# ============================================
def get_codespace_url():
    cs = os.environ.get('CODESPACE_NAME', '')
    return f"https://{cs}-8080.preview.app.github.dev" if cs else None

def get_ip():
    try:
        return requests.get('https://api.ipify.org').text
    except:
        return None

# ============================================
# MAIN
# ============================================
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
        print(f"{R}[-] Nomor tidak valid!{N}")
        return
    
    domain = input(f"{Y}[?] Domain (google/nasa/instagram): {N}").strip() or 'google'
    
    print(f"{C}\n[!] Ekstensi:{N}")
    print(f"{C}  1. com    2. co.id  3. go.id  4. gov{N}")
    print(f"{C}  5. net    6. org    7. id    8. my{N}")
    print(f"{C}  9. jp     10. uk    11. Custom{N}")
    e = input(f"{Y}[?] Pilih (1-11): {N}").strip()
    
    ext_map = {
        '1':'com', '2':'co.id', '3':'go.id', '4':'gov',
        '5':'net', '6':'org', '7':'id', '8':'my',
        '9':'jp', '10':'uk'
    }
    
    if e == '11':
        extension = input(f"{Y}[?] Ekstensi: {N}").strip()
    else:
        extension = ext_map.get(e, 'com')
    
    # Generate homograph domain
    homo_domain = generate_homograph(domain)
    
    # Generate homograph extension
    homo_ext = generate_ext_homograph(extension)
    
    # Buat link
    link = f"https://{homo_domain}.{homo_ext}"
    link += random.choice([
        '/', '/home', '/dashboard', '/login', '/settings', 
        '/profile', '/admin', '/api/v1', '/auth', '/verify',
        '/confirm', '/payment', '/order', '/history',
        '/download', '/upload', '/share', '/support', '/help',
        '/account', '/manage', '/control', '/panel'
    ])
    link += '?' + random.choice(['id', 'ref', 'token', 'session', 'page', 'view', 'mode', 'action'])
    link += '=' + ''.join(random.choices(string.ascii_letters + string.digits, k=8))
    
    wa_link = f"https://wa.me/{target}?text={link}"
    
    print(f"\n{G}╔══════════════════════════════════════════════════╗{N}")
    print(f"{G}║  🔗 HOMOGRAPH SUPER MIRIP GENERATED!            ║{N}")
    print(f"{G}╚══════════════════════════════════════════════════╝{N}")
    print(f"{C}  📱 Target  : {target}{N}")
    print(f"{C}  🌐 Domain  : {homo_domain}{N}")
    print(f"{C}  📁 Ext     : {homo_ext}{N}")
    print(f"{C}  🔗 Link    : {link}{N}")
    print(f"{C}  💬 WA      : {wa_link}{N}")
    print(f"{C}  🖥️  Server  : {url}{N}")
    print(f"\n{Y}  ⚠️  Kirim link ini ke target!{N}")
    print(f"{Y}  ⚠️  Target akan melihat 404 Google{N}")
    print(f"{Y}  ⚠️  50+ DATA akan muncul di terminal + Telegram{N}")
    print(f"\n{C}  📝 Contoh domain asli vs homograph:{N}")
    print(f"     Asli    : {domain}.{extension}")
    print(f"     Homograph: {homo_domain}.{homo_ext}")
    print(f"{G}╚══════════════════════════════════════════════════╝{N}")
    
    with open('links.txt', 'a') as f:
        f.write(f"{time.strftime('%Y-%m-%d %H:%M:%S')} | {target} | {link}\n")
    print(f"\n{G}[+] Saved to links.txt{N}")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print(f"\n{Y}[!] Exiting...{N}")
        sys.exit(0)
    except Exception as e:
        print(f"{R}[-] Error: {e}{N}")
        sys.exit(1)

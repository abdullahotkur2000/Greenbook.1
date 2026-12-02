#!/usr/bin/env python3
"""Repair Reading & Writing text where PDF extraction pulled accented letters out of words.
Example: "Gabriela Gonz lez and team ... á" -> "Gabriela González and team ...".
Every replacement below was checked against the surrounding text by hand. Run once: python3 tools/fix_accents.py
"""
import json, re, glob, os
DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'data')
FIX = [
 (r'\bV mos\b','Vámos'),(r'\bNamb\b','Nambé'),(r'\bDin\b','Diné'),(r'\bOph lie\b','Ophélie'),(r'\bColetivo Ch \.','Coletivo Chá.'),
 (r'\bL pez\b','López'),(r'\bJ nger\b','Jünger'),(r'\bAlem n\b','Alemán'),(r'\bGrimk (?=[,.\s])','Grimké'),(r'\bS ng I Sing\b','Sông I Sing'),
 (r'\bHumpen der\b','Humpenöder'),(r'\bM nica\b','Mônica'),(r'\bChlo Zhao','Chloé Zhao'),(r'\bNicol s\b','Nicolás'),(r'\bYucat n\b','Yucatán'),
 (r'\bSue o\b','Sueño'),(r'\bSue os\b','Sueños'),(r'\bsue os\b','sueños'),(r'\bcanci n\b','canción'),(r'\bSan Jos (?=[.,\s])','San José'),
 (r'\bAng lica\b','Angélica'),(r'\bCaf \]','Café]'),(r'\bMu oz\b','Muñoz'),(r'\bMa analand\b','Mañanaland'),(r'\bPap (?=[\[\s.,])','Papá'),
 (r'\bGonz lez\b','González'),(r'\bVel zquez\b','Velázquez'),(r'\bCardel s\b','Cardelús'),(r'\balacr n\b','alacrán'),
 (r'\bLlu s Dom nech\b','Lluís Domènech'),(r'\bFr d ric\b','Frédéric'),(r'\bVicu a\b','Vicuña'),(r'\bvicu a\b','vicuña'),(r'\bvicu as\b','vicuñas'),
 (r'\bS mi\b','Sámi'),(r'\bclich d\b','clichéd'),(r'\bK rm n\b','Kármán'),(r'\bC rdoba\b','Córdoba'),(r'\bCr nica\b','Crónica'),
 (r'\bCoyoac n\b','Coyoacán'),(r'\bMontr al\b','Montréal'),(r'\bQu bec\b','Québec'),(r'\bEsplandi n\b','Esplandián'),
 (r'\bMar a Irene Forn s\b','María Irene Fornés'),(r'\bForn s\b','Fornés'),(r'\bH ctor\b','Héctor'),(r'\bAlc zar\b','Alcázar'),
 (r'\bRinc n\b','Rincón'),(r'\bSebasti n\b','Sebastián'),(r'\bCupe o\b','Cupeño'),(r'\bLuise o\b','Luiseño'),(r'\bBr ncu i\b','Brâncuși'),
 (r'\bAbrah o\b','Abrahão'),(r'\bJo o\b','João'),(r'\bBalc rcel\b','Balcárcel'),(r'\bJos Mart (?=,)','José Martí'),(r'\bMart\b(?= )','Martí'),
 (r'\bpi ata\b','piñata'),(r'\bpi atas\b','piñatas'),(r'\bS nchez\b','Sánchez'),(r'\bZitk la- (?=\()','Zitkála-Šá '),(r'\bm gicos\b','mágicos'),
 (r'\(Diné \)','(Diné)'),
]
LONE = re.compile(r'[ \t]?(?<!\w)[éèáíóúñüöçãâêôàłą](?!\w)')
changed_q = 0
for f in sorted(glob.glob(os.path.join(DATA, 'c*.js'))):
    s = open(f, encoding='utf-8').read(); m = re.match(r'QB_CHUNK\((\d+),', s); D = json.loads(s[m.end():s.rindex(')')]); ch = 0
    for qid, d in D.items():
        def fix(t):
            if not isinstance(t, str) or len(t) > 20000 or not LONE.search(t): return t
            for a, b in FIX: t = re.sub(a, b, t)
            t = LONE.sub('', t)
            return re.sub(r'[ ]{2,}', ' ', t)
        new = {k: (fix(v) if k in ('p', 'st', 'e') else [fix(c) for c in v] if k == 'c' and 'cw' not in d else v) for k, v in d.items()}
        if qid == 'e3bbf2bf' and len(new['c']) == 3:   # choice C and D were merged in the source
            c = new['c'][2]; i = c.index('The Choctaw Code Talkers, not'); new['c'] = new['c'][:2] + [c[:i].strip(), c[i:].strip()]
        if new != d: D[qid] = new; ch = 1; changed_q += 1
    if ch: open(f, 'w', encoding='utf-8').write(f'QB_CHUNK({m.group(1)},' + json.dumps(D, ensure_ascii=False, separators=(',', ':')) + ');')
print('questions repaired:', changed_q)

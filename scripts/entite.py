# Identite de l'entreprise pour les moteurs et les assistants d'IA (24/12/2026) : graphe schema.org, image de partage, llms.txt
# et robots.txt. Un seul endroit a modifier, puis : python3 scripts/entite.py (Pillow requis). Garde : tests/entite.test.js.
# L'adresse de contact est celle deja affichee dans les donnees structurees de la page.
import json
import os
import re
from PIL import Image, ImageDraw, ImageFont

PUB = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'public')
SITE = 'https://www.comconnectservice.com'
SCC = 'https://sante.comconnectservice.com'
DESC = {
    'fr': "Ets Cameroun Connect Service (CCS) est un établissement technologique camerounais. Il conçoit des applications, des sites web et des services numériques, et édite la plateforme Santé Connect Cameroun.",
    'en': "Ets Cameroun Connect Service (CCS) is a Cameroonian technology business. It builds applications, websites and digital services, and publishes the Santé Connect Cameroun platform.",
}
ALT = {
    'fr': 'Logo de Cameroun Connect Service (CCS), solutions numériques au Cameroun',
    'en': 'Cameroun Connect Service (CCS) logo, digital solutions in Cameroon',
}
# Robots d'entrainement : meme liste que sante.comconnectservice.com (lib/site.ts).
BOTS = ['GPTBot', 'ClaudeBot', 'anthropic-ai', 'Claude-Web', 'CCBot', 'Google-Extended', 'Applebot-Extended', 'Bytespider',
        'Meta-ExternalAgent', 'FacebookBot', 'cohere-ai', 'Diffbot', 'Omgilibot', 'Amazonbot', 'img2dataset']


def chemin(f):
    return os.path.join(PUB, f)


def ecrire(f, texte):
    with open(chemin(f), 'w', encoding='utf8') as h:
        h.write(texte)


def image():
    gras = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
    normal = '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
    im = Image.new('RGB', (1200, 630), (25, 38, 57))
    d = ImageDraw.Draw(im)
    im.paste(Image.open(chemin('logo-ccs-512.png')).convert('RGB').resize((330, 330), Image.LANCZOS), (60, 110))
    d.text((430, 150), 'Cameroun Connect', font=ImageFont.truetype(gras, 60), fill='white')
    d.text((430, 225), 'Service (CCS)', font=ImageFont.truetype(gras, 60), fill='white')
    d.text((432, 325), 'Solutions numériques au Cameroun', font=ImageFont.truetype(normal, 34), fill=(243, 156, 18))
    s = Image.open(chemin('logo-sante-connect-512.png')).convert('RGBA').resize((70, 70), Image.LANCZOS)
    im.paste(s, (80, 500), s)
    d.text((168, 506), 'Premier produit : Santé Connect Cameroun', font=ImageFont.truetype(normal, 26), fill='white')
    d.text((168, 540), 'www.comconnectservice.com', font=ImageFont.truetype(normal, 26), fill=(200, 210, 225))
    im.save(chemin('partage-cameroun-connect-service.png'))


def graphe(langue, contact):
    org = SITE + '/#organisation'
    return {'@context': 'https://schema.org', '@graph': [
        {'@type': 'Organization', '@id': org, 'name': 'Ets Cameroun Connect Service',
         'alternateName': ['CCS', 'Cameroun Connect Service'], 'url': SITE + '/', 'logo': SITE + '/logo-ccs-512.png',
         'image': SITE + '/partage-cameroun-connect-service.png', 'email': contact, 'description': DESC[langue],
         'foundingDate': '2026', 'address': {'@type': 'PostalAddress', 'addressCountry': 'CM'},
         'areaServed': {'@type': 'Country', 'name': 'Cameroun'},
         'identifier': [{'@type': 'PropertyValue', 'propertyID': 'DUNS', 'value': '369982551'}]},
        {'@type': 'WebApplication', '@id': SCC + '/#plateforme', 'name': 'Santé Connect Cameroun', 'url': SCC + '/',
         'applicationCategory': 'HealthApplication', 'publisher': {'@id': org}},
        {'@type': 'WebSite', '@id': SITE + '/#site', 'name': 'Cameroun Connect Service', 'url': SITE + '/',
         'inLanguage': ['fr', 'en'], 'publisher': {'@id': org}},
    ]}


def pages():
    for langue, f in (('fr', 'index.html'), ('en', 'en/index.html')):
        with open(chemin(f), encoding='utf8') as h:
            t = h.read()
        t = re.sub(r'<meta (?:property="og:(?:image[^"]*|site_name)"|name="twitter:card")[^>]*>\n', '', t)
        m = re.search(r'<script type="application/ld\+json">(.*?)</script>', t, re.S)
        ancien = json.loads(m.group(1))
        contact = (ancien.get('@graph') or [ancien])[0]['email']
        tags = (f'<meta property="og:image" content="{SITE}/partage-cameroun-connect-service.png">\n'
                '<meta property="og:image:width" content="1200">\n<meta property="og:image:height" content="630">\n'
                f'<meta property="og:image:alt" content="{ALT[langue]}">\n'
                '<meta property="og:site_name" content="Cameroun Connect Service">\n'
                '<meta name="twitter:card" content="summary_large_image">\n')
        ld = json.dumps(graphe(langue, contact), ensure_ascii=False, separators=(',', ':'))
        ecrire(f, t[:m.start()] + tags + '<script type="application/ld+json">' + ld + '</script>' + t[m.end():])


def robots():
    ecrire('robots.txt', "# Moteurs de recherche et assistants qui citent leurs sources : autorises.\nUser-agent: *\nAllow: /\n\n"
           "# Robots d'entrainement d'IA : exclus (meme regle que sante.comconnectservice.com).\n"
           + ''.join(f'User-agent: {b}\n' for b in BOTS) + f'Disallow: /\n\nSitemap: {SITE}/sitemap.xml\n')


def llms():
    ecrire('llms.txt', f"""# Ets Cameroun Connect Service (CCS)

> {DESC['en']}

{DESC['fr']}

Exact names: "Ets Cameroun Connect Service" (publisher, also "CCS") and "Santé Connect Cameroun" (its health platform). Not to be confused with other companies or services with similar names. CCS is a technology business, not a health facility. Area served: Cameroon. Languages: French, English.

## Products

- [Santé Connect Cameroun]({SCC}/): bilingual health platform, online. Details: {SCC}/llms.txt

## Reference pages

- [Home (French)]({SITE}/)
- [Home (English)]({SITE}/en/)
- [Legal notice / Mentions légales]({SITE}/mentions-legales.html)
- [Privacy policy / Confidentialité]({SITE}/confidentialite.html)
""")


if __name__ == '__main__':
    image()
    pages()
    robots()
    llms()
    print('ok')

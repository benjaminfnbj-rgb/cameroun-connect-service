'use strict';
// Loi n° 2010/021 du 21/12/2010 (commerce électronique), art. 30 : l'éditeur d'un site marchand ou de présentation
// s'identifie en clair (nom, forme, immatriculation, siège, contact). Une identification « sur demande » ne suffit pas.
// Identité alignée sur le dépôt de l'application (lib/entreprise.ts) : à modifier ensemble.
const test = require('node:test');
const assert = require('node:assert');
const fs = require('node:fs');
const path = require('node:path');

const RACINE = path.join(__dirname, '..', 'public');
const PAGES = {
  fr: fs.readFileSync(path.join(RACINE, 'mentions-legales.html'), 'utf8'),
  en: fs.readFileSync(path.join(RACINE, 'en', 'legal-notice.html'), 'utf8'),
};

for (const [langue, html] of Object.entries(PAGES)) {
  test(`mentions légales (${langue}) : l'éditeur est identifié en clair`, () => {
    for (const fait of [
      'Ets Cameroun Connect Service',
      'FEZEU NZALI BENJAMIN JUNIOR',
      'RC/BJN/2026/A/15',
      '369982551',
      '+237 656 22 53 67',
      'contact@comconnectservice.com',
    ]) {
      assert.ok(html.includes(fait), `${langue} : « ${fait} » absent des mentions légales`);
    }
    assert.match(html, /Bandjoun/, `${langue} : siège (Bandjoun) absent`);
  });

  test(`mentions légales (${langue}) : plus d'identification « sur demande »`, () => {
    assert.doesNotMatch(html, /sur demande écrite|upon written request/i, `${langue} : l'immatriculation ne doit pas être réservée à la demande`);
    assert.doesNotMatch(html, /le représentant légal de Cameroun Connect Service|the legal representative of Cameroun Connect Service/i,
      `${langue} : le directeur de la publication doit être nommé`);
  });
}

test('« Bandjoun » reste réservé aux mentions légales (exception de l\'art. 30)', () => {
  const autorises = new Set(['mentions-legales.html', 'legal-notice.html']);
  const fautes = [];
  const parcourir = (d) => {
    for (const e of fs.readdirSync(d, { withFileTypes: true })) {
      const p = path.join(d, e.name);
      if (e.isDirectory()) { parcourir(p); continue; }
      if (!/\.(html|js|json|xml|txt|css)$/.test(e.name) || autorises.has(e.name)) continue;
      if (/Bandjoun/i.test(fs.readFileSync(p, 'utf8'))) fautes.push(path.relative(RACINE, p));
    }
  };
  parcourir(RACINE);
  assert.deepStrictEqual(fautes, [], `« Bandjoun » ne doit apparaître que dans les mentions légales : ${fautes.join(', ')}`);
});

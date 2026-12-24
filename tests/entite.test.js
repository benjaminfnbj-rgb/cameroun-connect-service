// Même entreprise décrite partout (24/12/2026) : identifiant partagé avec sante.comconnectservice.com, image de partage, llms.txt.
const test = require('node:test');
const assert = require('node:assert');
const fs = require('node:fs');
const path = require('node:path');
const lire = f => fs.readFileSync(path.join(__dirname, '..', 'public', f), 'utf8');

for (const page of ['index.html', 'en/index.html']) {
  test(`${page} : graphe d'entité et image de partage`, () => {
    const h = lire(page);
    const g = JSON.parse(h.match(/<script type="application\/ld\+json">([\s\S]*?)<\/script>/)[1])['@graph'];
    const org = g.find(n => n['@type'] === 'Organization');
    assert.equal(org['@id'], 'https://www.comconnectservice.com/#organisation');
    assert.equal(org.name, 'Ets Cameroun Connect Service');
    assert.ok(g.some(n => n['@id'] === 'https://sante.comconnectservice.com/#plateforme'));
    // Ni ville du siège, ni « holding », ni adresse personnelle, ni type « établissement de soins ».
    assert.doesNotMatch(JSON.stringify(g), /Bandjoun|holding|gmail|birth|Medical|Physician/i);
    assert.equal((h.match(/property="og:image" /g) || []).length, 1);
  });
}

test('image de partage 1200 x 630', () => {
  const b = fs.readFileSync(path.join(__dirname, '..', 'public', 'partage-cameroun-connect-service.png'));
  assert.deepEqual([b.readUInt32BE(16), b.readUInt32BE(20)], [1200, 630]);
});

test('llms.txt et robots.txt : recherche ouverte, entraînement exclu', () => {
  assert.match(lire('llms.txt'), /^# Ets Cameroun Connect Service \(CCS\)/);
  const r = lire('robots.txt');
  assert.match(r, /User-agent: GPTBot/);
  assert.doesNotMatch(r, /OAI-SearchBot|PerplexityBot|Googlebot/);
});

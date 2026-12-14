// Checks 📐 Concept numbers are unique and every "Concept N" / "Topic N Concept K" reference points
// at a box that exists in that topic. Also checks tags and that T/F and MCQ questions parse.
// Usage: node tools/check_concepts.js .
const fs = require('fs'); const root = process.argv[2] || '.';
const src = fs.readFileSync(root + '/site/app.js', 'utf8');
const grab = (a, b) => src.slice(src.indexOf(a), src.indexOf(b));
eval(grab('function parseQuestions', '// split a worked answer'));
eval(grab('function refsOf', '// "📖 Read the notes"'));
const notes = fs.readdirSync(root + '/notes').sort();
const where = {}; let bad = 0;
const topicOf = f => +f.slice(0, 2);
for (const f of notes) {
  const s = fs.readFileSync(`${root}/notes/${f}`, 'utf8');
  for (const m of s.matchAll(/^###\s+📐\s+Concept\s+(\d+):/gm)) {
    const n = +m[1];
    if (where[n]) { console.log('DUP Concept', n, where[n], f); bad++; }
    where[n] = topicOf(f);
  }
}
const nums = Object.keys(where).map(Number).sort((a, b) => a - b);
console.log('concepts', nums.length, 'from', nums[0], 'to', nums[nums.length - 1]);
nums.forEach((n, i) => { if (n !== i + 1) { console.log('GAP at', i + 1); bad++; } });
// every reference, in notes, questions and mocks
const check = (file, here) => {
  const s = fs.readFileSync(file, 'utf8');
  for (const line of s.split('\n')) {
    if (/^###\s+📐/.test(line)) continue;
    for (const r of refsOf(line, here)) {
      if (r.eq && where[r.eq] !== r.topic) { console.log(`BAD REF ${file}: Concept ${r.eq} looked up in Topic ${r.topic}, lives in Topic ${where[r.eq]}`); bad++; }
    }
  }
};
notes.forEach(f => check(`${root}/notes/${f}`, topicOf(f)));
fs.readdirSync(root + '/questions').forEach(f => check(`${root}/questions/${f}`, topicOf(f)));
fs.readdirSync(root + '/mock').forEach(f => check(`${root}/mock/${f}`, 0));
// question types and tags
for (const f of fs.readdirSync(root + '/questions').sort()) {
  const p = parseQuestions(fs.readFileSync(`${root}/questions/${f}`, 'utf8'), { file: 'questions/' + f, n: topicOf(f) });
  for (const q of p.qs) {
    if (/true\s*or\s*false/i.test(q.title) && q.type !== 'tf') { console.log('TF NOT PARSED', q.key); bad++; }
    if (/multiple\s*choice/i.test(q.title) && q.type !== 'mcq') { console.log('MCQ NOT PARSED', q.key); bad++; }
    if (q.part === 'tut' && !q.tut) { console.log('NO TAG', q.key); bad++; }
    if (!q.from && q.type !== 'tf') { console.log('NO FROM', q.key); bad++; }
  }
}
console.log('problems:', bad); process.exit(bad ? 1 : 0);

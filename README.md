# Bus Lock: Business Law Lock-In

Cram notes and a practice site for the **Business Law** final exam (Irish law), built from your **29 pages of typed notes**.

**Practice site:** https://lanceyprance.github.io/buslock/ (once GitHub Pages is on: Settings → Pages → the branch with these files, folder `/ (root)`).

---

## The exam

- **Date and layout:** not in your notes. The mocks assume **2 hours, four questions, closed book**: short answers on the legal system plus **problem questions** (contract, negligence, employment, consumer, regulation). Tell me the real layout and I'll redo the mocks.
- **No past papers** were in what you sent.
- Every problem answer uses **IRAC**: Issue, Rule, Apply, Conclude ([Topic 19](notes/19-problem-questions.md)).

---

## Where to start

1. [TOPICS.md](TOPICS.md): the 19 topics, weights and your progress.
2. [PLAN.md](PLAN.md): day by day, after your EC and SSD exams.
3. [Law toolkit](formula-sheet.md): every case, Act, test and list to learn by heart, on one page.

---

## What's in the repo

| Folder / file | What |
|---|---|
| `notes/` | One file per topic. A diagram for each big idea, "How to read this diagram", 📐 Concept boxes, 🧠 checks, a worked problem and a method table. |
| `questions/` | One end-of-topic test per topic. **Part A:** core questions from your notes (tagged with the notes page). **Part B:** true/false, multiple choice, apply and problem questions. |
| `mock/` | Three mock finals, four questions each, with model answers and marking guides. |
| `formula-sheet.md` | The law toolkit: every learn-by-heart list on one page. (The file name stays the same as the other subjects' repos, for the hub.) |
| `questions-asked.md` | Your confusion questions, logged under each topic. Also the **slips I found in your notes**. |
| `img/` | The diagrams (SVG). Your notes are typed text, so there were no slides to crop. `tools/diagrams.py` draws them all. |
| `site/`, `index.html` | The practice site. It reads the markdown at runtime. Progress is saved in your browser (prefix `bl:`). |
| `tools/` | Checks: links, site parsing, concept numbers; and the diagram generator. |

---

## About the answers

There are **no official answers**. Every model answer here is **mine**, written from your notes and checked against Irish law.

Where your notes had a slip (a wrong year, $ instead of €, a typo in a name), there's a ⚠️ note in the topic and a list in [questions-asked.md](questions-asked.md).

A few **extra cases** that aren't in your notes are marked "Extra" (e.g. Carlill, Pim Bros, Hyde v Wrench, Olley, Re McArdle, the Domino's drivers case). Use them for bonus marks, but your notes' cases come first.

**Concept numbers** (📐 Concept 1 to 108) are global across the repo. "Topic 10 Concept 50" jumps to the duty of care.

---

## Reading style (dyslexia-friendly)

- One idea per line. Short sentences.
- Tables instead of long paragraphs.
- Bold for the words to learn.
- A memory hook for every list.

---

## Checks

```bash
python3 tools/check_links.py
```

```bash
node tools/check_site_parse.js .
```

```bash
node tools/check_concepts.js .
```

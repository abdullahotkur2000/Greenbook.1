# Greenbook – SAT practice (v4)

A free, offline-capable, Bluebook-style practice app for the digital SAT. It runs entirely in the browser, with no account and no server.

- **4,100+ questions** (Reading & Writing and Math) in a filterable library
- **Timed practice tests** and adaptive full-length tests with a break, a Desmos calculator and a reference sheet
- **Analytics**: accuracy by skill and difficulty, pacing, streaks, daily goal, past results
- **Vocab notebook** with spaced repetition, built from words you highlight while solving
- **Installable PWA** that works offline once questions are saved to the device

## What's new in v4.5

| Area | Change |
| --- | --- |
| **Generated tests closer to the real SAT** | Each module now draws its domain counts from College Board's test specs instead of copying one fixed sequence. R&W uses Craft and Structure 6–8, Information and Ideas 6–7, Standard English Conventions 6–8 and Expression of Ideas 4–6 per module. Math uses Algebra 7–8, Advanced Math 7–8, Problem-Solving and Data Analysis 3–4 and Geometry and Trigonometry 3–4. Every test has a different mix. |
| **Grid-in share** | Each Math module has 5–6 student-produced response questions (about 25%, as on the real test), placed anywhere after the first question. |
| **Real ordering** | R&W keeps the real domain order and gets harder inside each domain, with Boundaries and Form/Structure/Sense mixed together. Math mixes domains and gets harder through the module. The question picker prefers the right skill, then the right type, then the right domain, then the closest difficulty, then questions you haven't solved. |
| **Score simulator** (new) | Each "Study next" skill shows **≈ +N pts**: how much your estimate would rise if that skill reached 88%. The list is sorted by that number. |
| **Fastest path to target** (new) | With a target score set, the Test-day plan chooses, one step at a time, the skill that adds the most points, and shows the score after each step. |
| **Bug: Smart review skipped test misses** | Smart review only showed "active" questions. Generated tests use non-active questions by default, so test mistakes never came back for review. They now do. |

## What's new in v4.4

| Area | Change |
| --- | --- |
| **Question text repaired** | PDF extraction had pulled accented letters out of names and words in 79 Reading & Writing questions ("Gabriela Gonz lez … á", "Chlo Zhao … é", "Navajo (Din )"). They now read correctly (González, Chloé Zhao, Diné). The script is `tools/fix_accents.py`. The Navajo sandpainting question (ca9dc00f), which was missing the words *iikááh* and *hataałii*, was fixed by hand. |
| **Broken question fixed** | In e3bbf2bf, choices C and D had been merged into one, leaving only 3 choices. |
| **Subscripts fixed** | Formulas and units that had lost their subscripts read correctly again: NH₃, N₂, H₂, PH₃, cm², mW/cm². |
| **IRT-style full-test score** | Full adaptive tests use a simple Rasch (1-parameter IRT) estimate. The same raw score is worth more on the harder Module 2 path, and the easier path is capped at 650, as on the real SAT. |
| **One score curve everywhere** | Analyze, test results and the IRT estimate share one curve shaped like Bluebook practice-test conversions. The old straight line was too harsh at the low end (30% correct showed ~300 instead of ~420). |
| **Pace coach** | In the Library, the timer turns amber when a question runs past real test pace (R&W 1:11, Math 1:35). |
| **Data cache refresh** | `DATA` in `sw.js` was bumped so installed copies download the repaired questions. |

## What's new in v4.3 (Bluebook parity, research-based)

Checked against College Board's Bluebook tools page and SAT structure page, plus learning-science guidance (IES on retrieval practice and interleaving).

| Area | Change |
| --- | --- |
| **5-minute alert** | Like Bluebook, a hidden timer comes back when 5 minutes remain in a module, turns red and shows a "5 minutes remaining" alert. |
| **Line reader** | Bluebook's focus tool: a reading band that follows your pointer or finger. Turn it on from **More** or press **L**. Alt + ↑/↓ moves it from the keyboard. Works in tests and in the Library. |
| **Grid-in entry rules** | Answers are limited to 5 characters (6 when negative). Only digits, `.`, `/` and a leading `-` can be typed, so no `%`, `$`, commas or mixed numbers. An **Answer preview** shows fractions stacked, as Bluebook does. |
| **Mixed weak drill** | 10 questions interleaved from your top-5 priority skills (Home → Quick practice, and Analyze → Study next). Interleaving beats practicing one topic at a time. |

## What's new in v4.2

| Area | Change |
| --- | --- |
| **Printable mistake sheet** | Analyze → Mistakes to fix → *Print mistake sheet* builds a clean, ink-friendly page (or PDF) with your 40 most recent misses: question, choices, your answer, the correct answer, why you missed it and the explanation. Follows the All / R&W / Math tab. Made for the night-before review. |
| **Grid-in scoring fix** | Long decimals are now accepted when truncated or rounded, as College Board allows (for example 3/17 as 0.176 or 2/3 as .666 / 0.667). Before, any form not in the answer list was marked wrong. Short answers like 0.18 are still wrong. |

## What's new in v4.1

| Area | Change |
| --- | --- |
| **Why you missed it** | After a wrong answer in the Library, tap a reason: careless slip, didn't know how, misread, or ran out of time. Analyze shows the mix and a specific fix for your most common one. |
| **Today's plan** (Home) | Replaces the bare goal card with three steps: clear Smart review, drill your top-priority skill, and (in the last two weeks) take a timed module. Shows a countdown to your SAT date. |
| **One skill ranking everywhere** | Home "Skills to work on", the "Top priority skill" quick practice and Analyze "Study next" now use the same points-to-gain ranking. Before, Home picked the lowest ratio, so a skill at 1/3 could outrank one at 20/40. |
| **Starter vocab deck** | 60 common Words in Context words with definitions and example sentences, added in one tap. They work in all four Vocab modes. |
| **Test score estimate** | Test results use the same scale as Analyze. Full tests show R&W, Math and Total separately instead of one 200–800 number from the whole test. |
| **Sturdier settings** | A damaged theme setting (for example from an old backup) no longer removes the accent color from the menu. |

## What's new in v4: a smarter Analyze page

| Area | Change |
| --- | --- |
| **Section tabs** | View All, Reading & Writing or Math on their own. |
| **Fairer score estimate** | Weighted by difficulty *and* by each domain's share of the real test (for example Algebra 35%, Geometry 15%), so drilling one area no longer skews the estimate. Shown on a 200–800 / 400–1600 scale with your target marked. |
| **Test-day plan** | Set your test date and target score: countdown, points still to gain, and last-week tips. |
| **Study next** | Skills ranked by points you can gain (low accuracy × how much the skill counts), each with a one-tap "Practice 10" set that starts with your misses. |
| **Skill map** | Every domain and skill × Easy / Medium / Hard, color-coded, with a mastery level and a Practice button. |
| **Mistakes to fix** | Total misses, easy misses (the costliest on the adaptive test), rushed misses and Smart review, each one tap to redo. |
| **Pacing** | Fast/slow × right/wrong against real test pace, plus time by difficulty and advice on what to change. |
| **Trends** | 30-day accuracy trend (7-day average), week-over-week change, a 16-week activity map and a chart of your test scores. |
| **Attempt history** | Every answer is now logged (`gb_log`, included in backups) so trends are real. Existing answers seed it on first load. |
| **Data fix** | Two questions were filed under "Cross-text Connections" instead of "Cross-Text Connections" and showed up as a separate skill. |

## What's new in v3

| Area | Change |
| --- | --- |
| **Smart review** (new) | Questions you miss return after 1, 3, 7, 14 and 30 days (Leitner-style). A "Smart review" card on the home screen shows what is due. Existing misses are picked up automatically. |
| **Estimated score** (new) | The Analyze page shows a rough Reading & Writing / Math / total range from your Library history, weighted by difficulty. The range widens when you have solved few questions, and nothing is shown until 20 questions per section. It is an estimate, not an official score. |
| **Smaller downloads** | All 10,360 question figures were converted from PNG to lossless WebP (pixel-for-pixel verified). The data folder shrank from 127 MB to 106 MB, and the offline Math pack from ~125 MB to ~105 MB. Old PNG data still loads. |
| **Faster** | Question lookups use an index instead of rebuilding and scanning a 4,000-item array on every call. This speeds up stats, the home screen and the library. |
| **Safer storage** | If the browser refuses to save (storage full or blocked), you now get a warning instead of silent data loss. |
| **Better updates** | The service worker no longer force-activates. An "Update ready" bar appears and asks before reloading, with an extra warning if a test is in progress. It also checks for updates hourly. |
| **Weak networks** | App files fall back to the cache after 4 seconds instead of hanging. |
| **Offline downloader** | Chunk ranges are computed from the data instead of hard-coded, and storage checks match the new sizes. |
| **Theme** | The first launch follows the device's light/dark setting. The existing Light/Dark switch still overrides it. |
| **PWA polish** | Manifest `id`, `lang`, categories and home-screen shortcuts (Library, Vocab, My Tests), plus a `<noscript>` message and a proper page title. |
| **Quality tooling** | `tools/validate.js` checks the whole question bank, and a GitHub Action runs it on every push. |

## Project layout

```
index.html                 the whole app (HTML, CSS, JS)
sw.js                      service worker (offline cache, update flow)
manifest.webmanifest       PWA manifest
data/meta.js               question index (id, section, skill, difficulty, answer)
data/c0.js … c82.js        question content in chunks of 50, loaded on demand
tools/validate.js          data integrity checker
tools/convert_images_webp.py   lossless PNG → WebP converter for the chunks
.github/workflows/         CI that runs the validator
```

## Run locally

Any static server works, for example:

```bash
python3 -m http.server 8000     # then open http://localhost:8000
```

Opening `index.html` directly from disk also works, but offline mode and installation need `http(s)`.

## Deploy (GitHub Pages)

1. Upload the whole folder, including `data/`, to a repository.
2. Settings → Pages → Branch: `main`, folder `/ (root)`.
3. After changing the app shell, bump `V` in `sw.js` so devices refresh. Bump `DATA` only when question data changed and cached chunks must be re-downloaded.

## Validate the data

```bash
node tools/validate.js
```

It verifies that every question has content, answers are in range, grid-in questions have an accepted answer, ids are unique and every embedded image is a valid PNG/WebP. The current bank passes with 0 errors.

## Your data and privacy

- Progress, settings and highlights live in your browser's `localStorage`. Use **Settings → Your data → Export backup** to move it between devices. A reminder appears every 14 days.
- Nothing is uploaded. Two optional features contact third parties: the word **translate/define** popup (Google Translate, MyMemory, dictionaryapi.dev) sends only the text you select, and the **Desmos** calculator loads from desmos.com.
- The bundled Desmos API key is Desmos's public demo key. If you publish this widely, request your own key at desmos.com/api and replace `DKEY` in `index.html`.

## Keyboard shortcuts

`A–D` or `1–4` answer · `←` `→` move · `M` mark for review · `E` eliminate choices · `L` line reader

## Notes and limits

- The score estimate is a heuristic. It is not an official SAT score, so use a full Bluebook test as the benchmark.
- Content is for personal study. Make sure you have the right to redistribute any question material before publishing the site.

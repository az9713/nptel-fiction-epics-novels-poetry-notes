# Separate editorial review: modules 01–18

Fiction: Epics, Novels and Poetry (IIT Roorkee/NPTEL, 61 lectures, 18 modules). Review date: 2026-11-30.

## Verdict

Yes, after three localized repairs. A reader who is new to literary study can learn the course's material from these modules. Each module keeps four kinds of statement apart: what the lecture recording says, what a primary text shows, what a named critic proposes and what the notes construct for teaching. The worked solutions show their reasoning step by step; none states a bare answer. This review found no invented quotation and no unsupported date in the course's main claims. It found one wrong cross-reference, one correction with no locatable source, and one German quotation that did not match its cited text. All three are repaired below.

This was a separate AI editorial pass by an agent that did not write the course. It is not certification by a human literary specialist. It did not include audiovisual review: no video, audio, board or slide was inspected.

## Scope and evidence

**Modules read.** All 18 modules were read in full from the Markdown mirrors, including all 125 worked solutions. Before reading, `scripts/build_reader.py` was run on the untouched tree. Every mirror, `status.json` and `index.html` came out byte-identical to a pre-review copy, so the mirrors were proven current. Each module's source map (`sources/module-NN-map.md`) was read before the module.

**Editorial standard.** The five-part standard of the science-editor skill was adapted to literary claims:

1. The claim is stated precisely.
2. Each critical term is defined where it is first used.
3. Each quotation or citation is accurate and located.
4. The limit of the claim is stated.
5. The claim is tied to a specific passage of the text.

**Mechanical quotation pass.** A script extracted every quoted string of three or more words from the 18 HTML pages and searched the retained texts in `sources/research/` and `sources/normalized/`. It found 81 quoted strings, and 30 of them occurred somewhere in the retained texts. Those 30 hits break down as follows:

- 19 are titles of works.
- 2 are hits in the wrong work. "She is forty" is a sentence the notes construct as a teaching example; it also occurs in *The Brothers Karamazov*. "May he rest in peace." is the notes' English gloss of Poe's Latin; it also occurs in *Solitude* chapter 16.
- 9 hits, 8 of them distinct, are real quotations found in the correct work: "I am this, I am that" (*Mrs Dalloway*), "He is young Leopold" (*Ulysses*), "barren shell of the moon" (*Portrait*), "I would prefer not to" and "With kings and counsellors" (*Bartleby*, hit twice), and "No origin story", "informatics of domination" and "New Jim Code" (Haraway and Benjamin).

The other 51 strings were checked by hand. They fall into four groups: titles; sentences the notes construct as teaching examples; student or caption claims that the notes quote in order to correct them; and one op-ed headline (Module 11). None was an invented quotation attributed to a published author. Some modern texts are not retained locally (Carver, Atwood, King's story, Cortázar's "Blow-Up"). For quotations from those texts, the review relied on the source maps' recorded reading.

**Primary texts re-opened in this review.** Each item below was read in a retained file in `sources/research/`.

- Ormsby *Don Quixote*: II.74 (the "For me alone was Don Quixote born" passage sits inside "said most sage Cide Hamete to his pen") and II.17 (the lion).
- Forster, *Aspects of the Novel*: Stein "tried to abolish time" (chapter II), the egg and paraboloid (chapter V), Lawrence's "bullying, and the honeyed sweetness" (chapter VII).
- Aveling's *Madame Bovary*, II.8: fifty-four years of service, the silver medal valued at twenty-five francs, "half-century of servitude", Catherine's masses and Homais's "What fanaticism!", "the masters bullied the servants, and these struck the animals".
- Garnett's *Anna Karenina*: I.29, II.25 and V.31. In II.25 the source says "like a shot bird"; the notes paraphrase it as "a wounded bird", which is acceptable.
- Joyce, *Portrait*, chapter II: the "barren shell of the moon" passage, in which Stephen watches his father and his father's cronies.
- *Mrs Dalloway*: "I am this, I am that". *Ulysses*, episode 14: "He is young Leopold".
- Cortázar, Spanish "Casa tomada": "Desde 1939 no llegaba nada valioso", "Han tomado parte del fondo", Rodríguez Peña. Blackburn's "Axolotl": the guard "likely thought I was a little cracked", "every axolotl thinks like a man".
- Melville, 1856 *Piazza Tales* scan: the death scene includes "'Lives without dining,' said I, and closed the eyes", followed by "With kings and counsellors". (The reviewer's recall said the narrator does not close the eyes. The retained text confirms the notes.)
- Kafka, *Die Verwandlung* (kafka.org): "zu einem ungeheueren Ungeziefer verwandelt" (this check led to repair 3). Gregor dies in his room after "die Turmuhr die dritte Morgenstunde schlug". The Bedienerin discovers the body: "es ist krepiert".
- Poe, "The Cask of Amontillado": the two conditions of revenge ("punish with impunity"; the avenger must "make himself felt as such").
- Dostoevsky, *Crime and Punishment*, Epilogue II: "Till now he had not opened it. He did not open it now", and "the beginning of a new story".
- Shelley, *Frankenstein* (1831 text): the introduction's Darwin qualification ("I speak not of what the Doctor really did"), and Victor's "yet another may succeed".
- Swift, *Gulliver's Travels*: III.3 "By a fundamental law of this realm, neither the king, nor either of his two eldest sons, are permitted to leave the island"; III.5 sunbeams from cucumbers and building houses "by beginning at the roof".
- García Márquez, Duke bilingual edition:
  - Chapter 7: "el estampido de un pistoletazo", called "el único misterio que nunca se esclareció", followed by the blood trail.
  - Chapter 12: the sheets, the ascent, and "Los forasteros, por supuesto, pensaron que ... su familia trataba de salvar la honra con la patraña de la levitación".
  - Chapter 15: José Arcadio Segundo, "más de tres mil personas", and "Aquí no ha habido muertos".
  - Chapter 16: "Llovió cuatro años, once meses y dos días. Hubo épocas de llovizna".
- Roh, 1925 preface (anthology preview): "the mystery does not descend to the represented world, but rather hides and palpitates behind it"; Spanish translation in the *Revista de Occidente*.

**Facts checked from general knowledge only, and not re-opened.** The following are consistent with standard reference facts but were not re-opened in a primary copy during this review:

- *Poetics* I, II, VI and XIII.
- Code civil 1804, articles 213–217, 220, 1421 and 1428.
- The *Madame Bovary* trial dates.
- The *Iliad* VI and XXIV details.
- The other publication and film dates in Modules 13 and 15.
- Fielding's preface: Gutenberg is unavailable; the author used mirror copies.
- *Midnight's Children*'s 1,001 children "within the first hour": the cited publisher page is not retained, and the retained Rushdie excerpt does not contain the phrase.

**Caption spans spot-checked.** 31 caption spans were read, at least one in every module, plus 2 single-line search hits. Each was compared with the notes' claim or correction:

| Module | Lecture and span | What the caption says | Result |
|---|---|---|---|
| 1 | L1 05:30–07:10 | Bakhtin's primary genres are "artistic, scientific" | Correction accurate |
| 1 | L1 21:00–23:30 | Aristotle's hero is "preeminently virtuous and just" | Correction accurate; attributed to the caption |
| 2 | L4 13:00–16:58 | Rama becomes an incarnation of Vishnu "by the time we read Tulsidas" | Bālakāṇḍa 15 correction accurate |
| 2 | L5 21:10–23:00 | The poem gives little personal life, "not even" Hector and Andromache | Iliad VI correction accurate |
| 3 | L8 01:50–04:30 | Cervantes's earlier life fell when "Andalucia was ruled by the Moors" | Chronology correction accurate |
| 3 | L11 24:00–26:00 | Avellaneda is the "reason why" Cervantes wrote his second volume | Composition qualification accurate |
| 4 | L18 09:10–09:40; L19 20:20–21:20 | Gregor "flies off the window" | Correction accurate |
| 5 | L20 12:00–12:30; L21 02:00–04:00 | *Madame Bovary* has no temporal marker | Stein correction accurate |
| 5 | L26 21:50–23:00 | George Eliot referred to as "he" | Pronoun correction accurate |
| 6 | L27 08:50–10:20 | No concept of a woman owning "lands and houses" | Code civil correction accurate |
| 7 | L35 16:00–16:30 | The term "coined by Henry James" | Correction to William James accurate |
| 7 | L35 19:10–20:15 | Moon passage given as Cranly's thoughts | Correction accurate |
| 8 | L38 26:40–27:30 | Montresor "at the point of narrating the story ... is sick" | Correction accurate |
| 9 | L39 05:50–06:30 | Perón's tenure "considered ... a military dictatorship" | Correction accurate |
| 9 | L39 31:20–31:50 | Independence "from Britain" | Correction accurate |
| 10 | L41 10:00–11:30 | Edwards says free will "requires the will to be isolated" | Correction accurate |
| 11 | L43 11:00–12:40 | "Thomas King is a pseudonym of Hartley Goodweather"; King "of Cherokee and Greek origins" | Both corrections accurate |
| 12 | L44 10:00–10:20 | The Renaissance began "in Italy in 1492 ... in England ... in 1886" | Unstable-chronology caveat accurate |
| 12 | L44 17:10–17:35 | Chekhov "died in 194" | Caveat accurate; the string is not repeated as a date |
| 13 | L48 01:20–01:55 | Term used in 1851; 1929 adverts for "air wonderer stories" | Magazine distinction accurate |
| 13 | L48 29:10–29:45 | Hector's corpse in "a persistent vegetative state" | Correction accurate |
| 14 | L51 12:50–14:40 | Variants "sha/Shila/Shela Sandoval" | Name correction accurate |
| 14 | L51 25:00–25:45 | Technology "has always been the domain of the male" | Wajcman qualification accurate |
| 15 | L52 05:20–06:00 | Elizabeth is a cousin in 1818, an adopted sister in 1831 | Notes agree with the lecture |
| 15 | L54 01:00–03:00 | "192" for Méliès; "Metropolis in 1926" | 1902 and 1927 corrections accurate; attributed to caption strings |
| 16 | L56 12:00–14:00 | Gombrowicz's "Pornografia ... a man that has become a child" | *Ferdydurke* container correction accurate |
| 16 | L57 38:13–38:38 | Gregor "flies out of the window"; a search of L55–L57 for "window" finds only this hit | Repair 2 |
| 17 | L59 34:27–36:02 | "Colonel Aureliano Buendía ... witnessed this incident" | Correction accurate |
| 17 | Single-line hits: L59 00:46, L59 23:16 | "published in 1987"; ice-nine in *Solitude* | Corrections accurate |
| 18 | L60 11:13–11:37 | Essay and novel "emerged almost simultaneously in the 19th century" | Montaigne 1580 correction accurate |

These spans test whether the notes carried caption errors into their prose. No caption error was found carried into the prose. This sample does not re-certify the author's sequential reading of all 61 captions.

**Module 11 dated-evidence boundary (Thomas King).** The module states four things:

1. King made the statement in an op-ed of 24 November 2025 titled "A most inconvenient Indian".
2. The op-ed URL returned 403 to the author and "could not be fully retrieved here".
3. CBC's report attributes the announcement to King, and CBC's later interviewee is Tanya Talaga, so the report is not an interview with King.
4. No genealogical certainty and no intent to deceive are claimed.

The retained files support items 1–3. `sources/research/king-2025/5TNQygmN0Zs.info.json` gives the CBC title, the upload date 2025-11-26, the duration of 438 s, and a description that dates the op-ed to "Monday". The captions attribute the statement at 18.5–28.7 s, and Talaga appears from 129.0 s. On 2026-11-30 this review also retrieved the op-ed text through a web search index. The page shows the headline "A most inconvenient Indian" and "Published November 24, 2025 Updated November 25, 2025". The Guardian, The Canadian Press and the National Post give the same date. The op-ed answers its own question about knowing deception with "no". Item 4 is therefore an accurate limit. The boundary is stated accurately, and no repair was made. The phrase "could not be fully retrieved here" stays true as a dated record of the author's pass.

## Located repairs

Line numbers refer to the final files.

### 1. Module 12: wrong cross-reference to the *Madame Bovary* fair

Location: `chapters/12-story-novel-comparison.html:15` (section `#spatial`), mirrored at `chapters/12-story-novel-comparison.md:102`. Original passage:

> The fair scene in *Madame Bovary*, already examined in Module 7, is a useful test.

The agricultural fair is the central reading of Module 6 (`06-tragedy-absurdity.html`, "Two speeches and a pair of hands", II.8). Module 7 is about the modern novel and does not discuss the fair. A reader who followed the reference would not find the scene. Applied replacement:

> The fair scene in *Madame Bovary*, already examined in Module 6, is a useful test.

All other cross-module references were checked, and each is correct: Module 7 to Module 5 (Sterne), Module 7 to Module 6 (free indirect discourse), Module 7 to Module 5 (Bloom and the cat), Module 7 to Module 6 (credit), Module 8 to Module 6, and Module 13 to Module 15 (Shelley). Module 4 links to `03-novel-commentary.html#reception`, which exists.

### 2. Module 16: a caption correction had no locatable source

Location: `chapters/16-magical-realism.html:8` (section `#reading`, anchored to L56 · 12:00), mirrored at `chapters/16-magical-realism.md:86`. Original passage:

> The later caption passage presents Gregor as flying out of a window; that is not the ending of the primary text.

The L55 and L56 captions contain no window claim. The claim occurs at L57 38:30: "Metamorphoses into an insect and flies out of the window in the end". Module 17, which covers L57, does not repeat the correction, so this sentence is the correction's only location. Under an L56 anchor, "the later caption passage" gave the reader no way to find the claim being corrected. Applied replacement:

> A later caption passage, in Lecture 57 at 38:30, presents Gregor as flying out of a window; that is not the ending of the primary text.

The rest of the paragraph is unchanged, including the statement that the discrepancy is not assigned to the lecturer.

### 3. Module 18: German quotation did not match its cited text

Location: `chapters/18-future-fiction.html:19` (section `#kafka`), mirrored at `chapters/18-future-fiction.md:91`. Original passage:

> The phrase *ungeheuren Ungeziefer* poses a useful problem.

The sentence links to kafka.org's text of *Die Verwandlung*, which the course retains as `sources/research/kafka-verwandlung.txt`. That text reads "zu einem ungeheueren Ungeziefer verwandelt". "Ungeheuren" is a variant spelling of the same word. This review did not check which printings use which spelling. The quotation did not reproduce the source it cites. Applied replacement:

> The phrase *ungeheueren Ungeziefer* poses a useful problem.

The repair does not change the argument. The teaching renderings and the Duden discussion of *Ungeziefer* are untouched.

### Supporting script change

`scripts/build_reader.py` used to overwrite `review_type` with `"assistant_self_review"` and reset `limitations` on every build. Without a change, the `status.json` update that records this review would be lost at the next build. The script now writes `review_type=state.get("review_type", "assistant_self_review")` and `limitations=state.get("limitations", [...the same two defaults...])`. Builds before this review produce the same output as before, because the values already stored equal the defaults.

## Observations not repaired

- **Attribution wording for content errors.** Module 7 line 165, Module 9 line 76 and Module 11 line 197 (Markdown mirror line numbers) attribute content errors to "the lecture". Errors at the level of single words are attributed to "acquired captions". In all three cases the captions contain the whole statement, so attributing it to the lecture recording is supported. The text was not changed.
- **Module 3 title.** The page title "Don Quixote: reading, authority and the making of a novel" differs from the title "The novel and the critique of inherited worlds" used in `build_reader.py` and `COVERAGE.md`. This is not a content error; it is left for the course owner.
- **Older self-review statements.** `index.html` (generated text: "assistant-reviewed modules") and the footers of 8 module pages still describe review as assistant self-review. Those statements were true for the author's pass, and the footers are outside this review's located-repair scope. The new sections in `QA.md` and `HANDOFF.md` state that this separate pass supersedes them for review status.
- **Low-contrast warnings.** A design hook reported three low-contrast text warnings on each edited page. They come from the shared stylesheet, not from the repaired passages. Restyling was outside this review's scope, so the stylesheet was not changed.

## Commands and results

| Command | Result |
|---|---|
| `python scripts/build_reader.py` (before any edit) | Output byte-identical to the pre-review copy: all mirrors, `status.json`, `index.html` |
| `python scripts/build_reader.py` (after repairs) | Only `12-story-novel-comparison.md`, `16-magical-realism.md` and `18-future-fiction.md` changed; `status.json` and `index.html` byte-identical |
| `python -X utf8 scripts/audit_structure.py` | Exit 0: 18 modules, 125 worked solutions, 83,558 words including solutions (+5 from repair 2), 0 flags |
| `python -X utf8 scripts/render_check.py chapters/12-story-novel-comparison.html chapters/16-magical-realism.html chapters/18-future-fiction.html` | Exit 0 on the first run: 1280 and 390 px; disclosure counts 7, 6 and 7; no overflow, page errors, duplicate IDs, broken images or remote requests |
| `python -X utf8 scripts/audit_sources.py` | 61 caption tracks match their hashes; 254 timestamp links in bounds; 0 errors |

## Remaining limits

- This was a separate AI editorial pass. It is not human specialist certification and not audiovisual review.
- Caption checking was a sample of 31 spans plus 2 single-line search hits, listed above, and was not a fresh complete reading.
- Primary texts were re-opened only at the passages listed above, not in full. The items in the "not re-opened" list rest on general knowledge and on the author's records. Modern copyrighted works that are not retained locally were judged against the author's recorded readings.
- The Module 11 op-ed text was read through a search-index copy on 2026-11-30. That copy was not saved to the course folder, and no genealogy was audited.
- Critical works known to the course only through the lectures (Frank, Hills, Gerlach, Faris, Lykke, Shiva and others) were checked for consistent attribution, not against their full texts.
- `qa/review-hashes.json` binds the final module files and this report by SHA-256.

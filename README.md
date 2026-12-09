# Jan Borch to Michał Borch, 8 June 1777

**Read in part: 15 of 24 cipher words (62.5%); nine holes.** Vetted partial reading (independent cross-model check and prior-art search; not externally confirmed).

In a letter from Warsaw to his son, Jan Jędrzej Józef Borch warns of possible danger over the Neapolitan affair. The five-line cipher passage is French, with French clear-text bridges in the otherwise Polish letter. The words directly read include the king of Spain, the queen, Hungary, intrigue, imprisonment, secrecy and the sea. Exact connectives and several verbs are doubtful; the letter records a warning, not an event that necessarily occurred.

**Zenodo DOI:** [10.5281/zenodo.24999567](https://doi.org/10.5281/zenodo.24999567) (all versions; v1.0.0 is [10.5281/zenodo.24999568](https://doi.org/10.5281/zenodo.24999568)).

## Manuscript and texts

Vasyl Stefanyk National Scientific Library of Ukraine, Lviv, fond 13 (Archiwum Borchów z Warklan), rkps 96, fol. 93v, digitized by Ossolineum, [PDF p. 161](https://dbs.ossolineum.pl/kzc/pobi.php?fond_13/rl_f13_rkps_96.pdf#page=161); complete letter pp. 160–163. [Cyphersolver catalogue 4567](https://cyphersolver.com/solve/4567.html).

- [Transcription](transcription.txt) and [literal line-by-line decryption](decryption.txt) of the entire cipher passage.
- [French reading](reading_fr.md) and [English translation](translation_en.md), retaining the nine word holes.
- [Key with evidence](key.json), [direct glosses](direct_gloss.tsv), [word ledger](words.tsv), [count](count.json), [transcription doubts](TRANSCRIPTION_DOUBTS.md).

## Method and prior work

Starting with the comparison values for the family code in Cyphersolver [#1496](https://github.com/dbourdeau/cyphersolver/pull/1496) and [#1500](https://github.com/dbourdeau/cyphersolver/pull/1500), we use period sibling glosses at [rkps 90, pp. 518–519](https://dbs.ossolineum.pl/kzc/pobi.php?fond_13/rl_f13_rkps_90.pdf#page=518) and Jan Borch's wrapper decipherment, pp. 585–589. Each of the 15 accepted words is spelled by signs supported by period readings. In particular 531 = ho is glossed in *honorable* on p. 519 and corroborated in Jan's wrapper. The independent Gemini transcription agrees on 54 of 56 literal cipher tokens; both differences fall in words that are already holes. Nine clear French bridge words are excluded; the surrounding Polish text is not part of the cipher count.

Jarosław Kurkowski, *Grand Tour Michała Borcha – życiowe rozterki uczonego arystokraty*, *Analecta* XXX/2 (2021), [p. 257 n. 155](https://www.ihnpan.pl/wp-content/uploads/2022/01/7-Kurkowski.pdf#page=35), prints the preceding context and explicitly leaves this cipher unread. Credit to Kurkowski for the edition. Focused searches by correspondent, date, cipher, DECODE, Cryptiana and Cyphersolver located no earlier continuous reading; this is not proof that unpublished ones do not exist.

The blot at the ninth sign of the first cipher line and the doubtful digit in line 5 remain unresolved. Further contemporary glosses could resolve the holes.

## Reproduce the edition

Python 3.10+ (standard library): run `python3 code/replay.py`. The script applies the documented key to the independent transcription and tests each word against the sign stream and attested values, re-creating the literal decode and count. No network access or images required. Word divisions are editorial; replay is not a held-out test. The independent transcription was fixed locally before comparison, and no pre-result Cyphersolver registry (#1023) timestamp is claimed.

See [sources and rights](SOURCES_AND_RIGHTS.md).

## AI disclosure

OpenAI Codex obtained and aligned period glosses, transcribed the cipher text, drafted the French reading and English translation and packaged the edition. Google Gemini independently transcribed the passage before seeing those results and checked each accepted word's period evidence. Anthropic Claude coordinated the research and review. No human specialist has verified each word; Craig Vander Galien directs the research and takes responsibility for the edition.

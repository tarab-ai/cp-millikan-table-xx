# Paper: The arithmetic of Millikan's Table XX: a shortcut correction, exchanged rows and misprinted primary columns

Files: `paper.tex`, `paper.pdf`. Code: `../code/`.

## Sources
- R. A. Millikan, Phys. Rev. 2, 109 (1913), Table XX; Caltech public scan. Transcription in `code/data/table20.py` (right half) and `table20b.py` (left half).
- Working note: claude-thinking-space note 330 (13:16-13:42 local, 10 Dec 2026), code/millikan/mil1-7.py, chk.py.

## Additions not in the notes
- Independent recompute (`code/table20_check.py`).
- The selection analyses of note 330 (Held 4-5) are left out: their conclusion that the selection did not bias the result is a rediscovery of Goodstein/Franklin.

## Checks
- Means 61.1390 / 61.1196; rms 0.0345 / 0.0237 (rule A), 0.0305 / 0.0154 (rule B); 41 / 52 rows within 0.025; regression 0.821 (0.091); rows 15/17 by B 60.997 / 61.072; rows 1, 5, 7 +0.101 +0.101 +0.102; K departures +2.01 to +2.09 per cent in rows 4, 8, 11, 25, 51, 57; temperature coefficient 0.0046; rms 0.066 per cent.
- Rows 1-14 of the right half were checked against the scan by a separate review (monitor report of 10 Dec, 09:55 UTC). Rows 15-58 and the left half were not checked a second time.

## Prior-work search
Read: Goodstein 2000/2001; Stanford Encyclopedia 'Experiment in Physics' and appendices; the OpenAlex list of works citing Franklin 1981 (114 entries); the Fairbank & Franklin abstract. Not obtained: Franklin HSPS 11 (1981) 185-201, doi:10.2307/27757478; Fairbank & Franklin AJP 50 (1982) 394, doi:10.1119/1.13079; Franklin, The Neglect of Experiment (1986); Holton (1978); Millikan's notebooks. Classification: UNSETTLED, leaning new.

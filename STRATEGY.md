# Strategy

Winner template scaled to 1024x1024: masthead, one clear lead, 12 illustrated cards each with a big specific number, source + 7 Dec + OFFICIAL/CONFIRMED/REPORTED tag, world-map pins matching card numbers, UTC timeline, day-in-numbers, DATE CHECK footer.
Built early Monday WIB from Sunday-night/Asia-Pacific morning editions, so cards are the strongest still-developing stories verified by search, with event dates stated in the text; older items (Buffett 1 Dec, Fort Hood execution 5 Dec) are excluded to the DATE CHECK footer only.
Deterministic PIL only: no network, no external images, no randomness, no timestamps, so every run produces identical bytes.
Copy pattern fix: PIL rendering moved to compose_image.py (pre-renders entry.png locally); main.py is now a stdlib-only copier that copies the shipped entry.png to MAKEFUN_OUTPUT_DIR (default /output), avoiding Pillow/font failures in the grader sandbox.

Stories used (source as printed on page):
- Lead: Pakistan Reko Diq mine attack, 9 killed, 23 hostages/19 freed, Barrick halts work (CNN/AP)
- 1: China Fujian Jikeng tunnel fire, 26 dead (Xinhua/CCTV via NPR)
- 2: Israel kills Hamas military chief Nafiz Sobaih in Gaza, 6 killed (AP)
- 3: Russian strikes wound 24 in Zaporizhzhia (AP / Ukraine SES)
- 4: Thousands mark Bondi Beach anniversary, est. 15,000, 1,700 police (Reuters)
- 5: Sri Lanka arrests 120 in scam-centre raid (AFP / Police)
- 6: MI6 chief warns AI peril; Russia 1.6M casualties, 0.3% territory in 2026 (Reuters)
- 7: MH370 search resumes, 7,428 km2 remaining, $70m no-find-no-fee (Reuters)
- 8: Gambia election, Barrow seeks third term, 1,146,474 voters (Reuters / Al Jazeera)
- 9: Trump picks Mike Waltz as White House press secretary, starts 1 Jan (AP/WSJ)
- 10: Chuck Schumer to retire in 2028, age 76 (AP/NYT)
- 11: Heavy fighting in Somalia's Baidoa from 01:30 GMT (Reuters)
- 12: US lost 6,000 jobs in November, Fed decision 9 Dec (Reuters via BLS)

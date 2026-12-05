# EXCEPTIONS

## 2026-12-04 - surah 100 (العاديات) - rebuild, doubled content removed

Source: mp3quran r2 mujawwad (reciter 106 محمد الطبلاوي, moshaf 10912). Master 182.48 s.

Before: repo total 197.71 s. The repo was LONGER than the master, which is the one direction that cannot happen for a cut taken from the master. Cause: doubled content, not a second take.
- 100002 (56.40 s) carried ayat 2 to 5 and then restarted the surah: basmala, ayah 1, ayah 2 again. The master runs ayah 5 straight into ayah 6 with no restart.
- 100008 (47.80 s) carried ayat 6 to 8 twice on top of the master's own repeat.

After: rebuilt from the master. Total 180.99 s (master minus 1.49 s, the tail beyond the 2.0 s ceiling).
- 100002 is now 6.64 s, ayah 2 only.
- 100008 is now 55.90 s: ayah 8 plus the master's own repeat of ayat 6, 7, 8, which is the reciter's own repeat and is kept.
- Endpoints: head 1.05 s in the master, under the ceiling, not padded. Tail cut to 2.00 s.
- All other surahs untouched by this entry.

Files affected: 100002.mp3, 100008.mp3 (content), and every file of the surah re-cut at master silence midpoints.

## 2026-12-05 - surah 109 (الكافرون) - silences restored

Source: mp3quran r2 mujawwad master (reciter 106, moshaf 10912), 73.26 s. Cut only, no gain, no normalising.

- Endpoints: head 0.81 s in the master, under the 1.5 s ceiling, not padded. Tail cut to 2.00 s after the last speech. New total 73.10 s, equal to master minus the 0.16 s tail beyond the ceiling.
- 109000 (basmala): the master has a 4.6 s silence after it (8.08-12.65 s). Cut at its midpoint, 10.365 s. Verified by boundary and duration, not by text: the ASR service does not read basmala-only files.
- 109001 to 109006: boundaries located by matching each published file against the master. Master has no pause at 109001/109002 (20.35 s) or 109002/109003 (28.40 s): the reciter runs on, so the cut sits at the speech junction and no gap was added. 109003/109004 (40.02 s), 109004/109005 (49.02 s) and 109005/109006 (61.36 s) are cut at the lowest-energy point between the located files.
- First and last word of each of 109001-109006 checked against the ayah text from an independent transcript: all pass.

# Tablawi tajweed repos - state for a cold resume

Repos: mahmoud01090723076-max/tablawi-tajweed-64 and -96. 6348 mp3 each (6236 ayat + 112 basmala files).
Naming: NNN000.mp3 = basmala as its own file, NNN001.. = the ayat. Surah 001 has no separate basmala file (001001 is the basmala ayah). Surahs 001 and 009 have no basmala file.
Formats: 64k = mp3 mono 44.1 kHz 64 kbps. 96k = mp3 mono 44.1 kHz 96 kbps.

## Job
The source trimmed every file's own head and tail, so the pause at every ayah boundary was lost. Restore it: re-cut each file at the MIDPOINT of the master's own silence at its two boundaries. Change nothing else. No gain pass, no normalising, no peak touching (user's instruction, cut-only). Endpoints: first file head ceiling 1.5 s, last file tail ceiling 2.0 s, ceilings not targets, never pad a file already inside the ceiling. Internal pauses keep exactly what the master has, midpoint to midpoint. Do not invent a gap at a join where the reciter runs straight on; those stay at the speech junction.

## Master (proven for 097-099, 101, 102)
mp3quran.net v3, reciter 106 محمد الطبلاوي, moshaf 10912 "حفص عن عاصم - المصحف المجود".
Files: https://cdn.mp3quran.net/audio/muhammad-tablawi/r2/NNN.mp3 (114 of them). mp3 16 kHz mono ~37-41 kbps.
Cut source = this master, upsampled to 44.1 kHz mono, encoded at the repo bitrate.
Proof: repo files transcribed match the master's ayat in order, and new total = master minus the endpoint reductions, exact to 0.01 s.

## Done and verified live (both repos)
097 commit 64k bba88b0597dddd73f8d08cfd806b466fbb17e8b0 / 96k 42eb440e0efc6b8a6d78c6cf308adb5c04d3aec0 (endpoint fix; first pass was ba9373d6 / 60811b03)
098 64k 8262dc6f8ef0d81fac08bc6fd46beb734c582792 / 96k 7bb59b08b474eedbec8cf583a152dc1458621730
099 64k 42af14872600254ab02b45ec55064a2f25967046 / 96k e85fe2b31e2c6f60528b1a1e3a78ae5c2b8bc588
100 64k 77608bc1a89f10354f060b9d89284d7e234c1c23 / 96k bea7c1b1588e68a694548cc7508fd460639e6951  (rebuild, doubled content removed, see EXCEPTIONS.md)
101 64k 00b23b842481c98e368b2b95028ea8f46f57695b / 96k 3e834e5c33b54867f195c49335bf4fabef65975c
102 64k 6279d78a26eb639a30a08f214bad169eb2c45a76 / 96k f33142ef52faf6671b1c5b805df3c0d0b6ce01f6
EXCEPTIONS.md exists at the root of both repos.

## Left to do
Surahs 103 to 114. Nothing else in this repo is pending.

## Open item
Surah 101, the a1/a2 join (القارعة into ما القارعة) sits at 18.02 s. There is no silence there; the full-file alignment put it there and short-clip ASR cannot confirm it. Next step: forced alignment of just those two words against the 12.9-19.4 s window of master 101.mp3. If it lands within 0.15 s of 18.02 keep it and note the confirmation in EXCEPTIONS.md; if it disagrees more, move the boundary and log both numbers; if the aligner gives nothing usable, leave 18.02 and log it as unresolved by ear.

## Method, step by step
1. Download the master for the surah.
2. silencedetect noise=-45dB d=0.15 on the master; note head and tail.
3. Transcribe the master with faster_whisper small (see /downloads/ab/fix.py, transcribe_window) to get per-word times.
4. Map the repo's files to the master's ayat by content (transcribe the repo files, compare first and last words).
5. Boundaries: silence midpoint where a pause exists; speech junction where the reciter runs on.
6. Endpoints: first file starts at speech_start minus 1.5 s (never below 0), last file ends at last_speech_end plus 2.0 s.
7. Cut from the master with ffmpeg -ss/-to, -ar 44100 -ac 1 -c:a libmp3lame -b:a 64k / 96k.
8. Gate: new total must equal master minus the endpoint reductions (within a few hundredths). Re-transcribe every new file and check the first and last words against the ayah.
9. Push one commit per repo with the git data API (blobs, tree with base_tree, commit, patch ref). Never force, never delete, never rebase.
10. Verify live by blob sha for every file.

## Flag rule
If a surah's repo total is LONGER than the master, stop. Transcribe the repo files and decide doubled content versus a different take. Doubled content: re-cut from the master and log it in EXCEPTIONS.md. Master short an ayah, or parts that will not sum: report, do not push.

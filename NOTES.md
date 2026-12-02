Restore: mkdir -p /tmp/work; clone branch audit-progress into /tmp/work; pip install faster-whisper; download model OdyAsh/faster-whisper-base-ar-quran;
sources from archive.org/download/Sheikh.Mohammed.Mahmood.al-tablawi.mojawad.uP.bY.ReDa.MoHamMeD/NNN.mp3 into /tmp/src; blobless sparse clone of main into /tmp/repo (040-056 files).
audit.py = junction ASR (resumable, prog/asrNNN.json); loc.py locates repo file in source; recut.py encodes from source; ana.py flags; refine.py proposes cuts.
Pushed so far: a171c7e (044:018/019, 044:027/028, 043:041/042).
Status 14:40: junction ASR done 043,044 (and 040 partial); audit2 running for rest. ana.py flags noisy (whisper timestamps +-0.4s). plan.py auto cut proposal NOT reliable yet (picks dips inside words; pauses are -25 dB noise floor, speech -10..-22). Use widest low run (>=0.5s) not deepest dip. Do not push auto cuts without head+tail ASR + fine energy review.
Verified manual example: 043:070/071 should be at ~2012.6 (pause 2012.2-2013.05), current 2013.86 is inside/after 'يطاف' (unfixed yet). 043:040/041 and 029/030: head begins with previous ayah's last word 'مبين' (cut early) unfixed.

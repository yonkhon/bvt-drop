# Backup voice when ElevenLabs is down (tested 22 Dec 2026)
Use it only after ElevenLabs speech has failed 3 times, about 10 minutes apart (a refused run is not charged; check account_get_usage).
1. vidiq_balance: at least 100 credits. 997 characters cost 14 credits on 22 Dec (the tool allows up to 28 per 1,000).
2. vidiq_voiceover_generate: script = the tagged narration (at most 5,000 characters; [excited] [nervous] [shouting] [whispers] [scared] [shocked] are acted out; write
   "..." instead of [pause]), voiceId TX3LPaxmHKxFdv7VOQHJ (Liam, energetic), output "url_and_audio". Then vidiq_job_poll until completed: the MP3 arrives attached and is
   saved to a local file named in the result. The hosted link itself cannot be downloaded from the shell, so do not leave out output.
3. Side lines: one short call each with another voice from vidiq_voiceover_list_voices (language en, showPicker false).
4. Word times without a transcription service: pip install pocketsphinx --break-system-packages, then
   python3 psalign.py narr.mp3 spoken.txt words.json   (spoken.txt = the script without the [tags]; same JSON shape voiceprep.py reads).
   Names the dictionary does not know must be added to LTS at the top (ARPAbet), for example 'tobin': 'T OW B IH N'. Word starts were within 0.11 s (median) of ElevenLabs' times.
5. Carry on as usual: voiceprep.py narr.mp3 words.json 1.15.

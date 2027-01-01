# From story to posted film

## What still runs in claude.ai (not here)
| Task | When (Melbourne) | What it does |
|---|---|---|
| Daily story (fast style) | 04:17 every day | Writes, voices, draws and posts one film on YouTube and Instagram |
| Evening review | 19:37 every day | Reads the numbers, updates its own lessons, sends one line |

Both keep their notes in claude.ai, so `docs/` here is the state of 2 Jan 2027. If the daily moves to Claude Code, switch the claude.ai one off first, or two films go up on one day.

## One film
1. **Story.** An open wish of the owner comes first. Otherwise write five different rules, drop every one that reminds you of something that exists, take the one with the strongest first picture and the clearest last line. One rule everybody carries where you can SEE it, Jake has the worst one, everyone laughs, only we know the secret, tries that get bigger and funnier, a real danger, a payoff far bigger than expected, a last joke or cold twist. 270 to 330 words, first person, words a 10 year old knows, one joke every 8 to 10 s, at most two other voices.
2. **Test on paper.** Read only the spoken words as a stranger and say in one sentence each: the rule, what he hides, why he shows it, what happens, the last twist. One of them unclear = rewrite before paying for voices.
3. **Timing** (from `LESSONS.md`): first event by 8 s, danger seen by 25 s and here by 45 s, Jake acts within 15 s, big secret by 65 s, whole film 95 to 105 s.
4. **Voices and song** with ElevenLabs, under 4,000 credits a film. Jake = Liam `VCgLBmBjldJmfphyB8sZ`, mum = Genevieve `QQdwP5hk1JyyWIo7BGvS`, deep man = Brian `UGTtbzgh3HObxRjWaSpr`. Steps in `kits/fast/GUIDE.md` section 3.
5. **Build** with the guide of the kit. Look at stills of every shot, fix, look again, about three rounds. This is where quality is made.
6. **Draw, sound, captions, cover, checks.** A sound for everything you see. Two mixes: with our own music, and without music.
7. **Watch it before posting.** A strip of about 48 pictures over the whole film, the first picture at full size. Then one `vidiq_video_watch` if there are 60 or more vidIQ credits: if the retelling misses the rule or the twist, fix it.

## Posting (vidIQ, both apps, costs no credits)
- Check with `vidiq_social_account_list` that the two Blockville accounts are the targets.
- Upload with `vidiq_video_upload`, cover with `vidiq_upload_image`, one `vidiq_social_post_draft_create` with two destinations, then `vidiq_social_post_publish`, then `vidiq_social_post_status` until both are done. Publish once, never twice.
- YouTube: public, category 24, not made for kids. Text = two story lines without the twist + "Subscribe for a new story every day! 🔔" + "#shorts #roblox #storytime #inthistown #animation".
- Instagram: the same two lines + "Follow for a new story every day! 🔔" + "#roblox #robloxstory #storytime #animation #reels".
- Title "In this town ..." + the worst one he got, under 60 letters, one emoji, scored with `vidiq_score_title`.
- Never put old Shorts on Instagram. Never comment or reply in his name.

## ZERO REELS (not posted)
- 105.1 s, 3,153 pictures, 8 long takes (cuts near 0, 19.9, 27.8, 39.0, 63.1, 71.5, 77.9 and 95.0 s).
- Story: the more reels you scroll the more respect you get; every reel takes one memory; Jake pulls the plug, everybody has zero, and the viewer's number still goes up. Words in `kits/town/dl/script.txt`.
- Voices, own music and word times are in `kits/town/dl/`, nothing has to be paid again. Sound: `python prep.py dl/narr.mp3 dl/ps.json`, `python score.py`, `python master.py`. Captions: `python captions.py`.
- He wanted the sound of youtu.be/ZFwBUTOrJwc on it. The uploader says it is not his and that he got a copyright claim, so it is not mixed in: post the version without music and add the sound inside the app.
- The draft was drawn small and fast. The full version was never drawn.

## How he shaped the look (his words)
- "i want like the roblox avatar shi, like just a t-shirt stick straight to the body and pants ... pasted straight to the face as 1 asset"
- "the hair for jake give him the old hair", "change the model bring back old jake"
- 25 Dec to 29 Dec, Blender films: liked the feeling and the texture, "the vid is good but i dont understand the everything part, nexst time make part like that more understandable"
- 30 Dec: "low quality like this but like good aniumation and camera angle and shi, with like a whole world built", then "yes bro this the one i want, now use this for the daily", "for the sotry just copy highviews one"
- 31 Dec: "it just looks like painted blocks not actual objects ... i need an an actual town not some 2d wall, and a camera moving around not fram snapping. texture detailed"
- 2 Jan: "no bro too detailed i mean the animations needs to be good but like low poly type"

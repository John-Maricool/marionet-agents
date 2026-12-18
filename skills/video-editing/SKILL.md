---
name: video-editing
description: Editing footage into watchable videos — story and pacing, cuts (jump, J and L, match), B-roll, captions and safe areas, audio levels, colour basics, reframing for vertical, export settings, and ffmpeg commands. Use when editing talking-head, screen-recording, tutorial, podcast or social videos.
---

# Video editing

## Story before effects
1. Watch or read everything first. Mark the best moments.
2. Build a **paper edit**: the order of the clips with in and out times, before touching effects.
3. Cut to the story: start with the strongest moment or the promise, remove anything that repeats, keep one idea per section.

## Pacing and cuts
- Cut out silences, filler words, false starts and repeated takes. Keep a breath where a point needs to land.
- **Jump cut:** a cut inside the same shot to remove a pause; hide it with a slight zoom (about 10-15%) or B-roll if it looks jarring.
- **J-cut / L-cut:** the next clip's audio starts before its picture (J) or the audio carries over the next picture (L). Makes conversations and transitions smooth.
- **Match cut:** cut on movement or on a matching shape. Cut on action, not in the middle of stillness.
- Something should change on screen every few seconds in fast social edits; tutorials can breathe longer.
- Plain cuts beat flashy transitions. Use a transition only when it means something (time passing, a new section).

## B-roll and graphics
- B-roll shows what is being said (the app on a phone, the code, the result). Never random stock footage.
- On-screen text and graphics: one message at a time, on screen long enough to read twice.
- Screen recordings: zoom into the area being discussed; hide private data (emails, keys, client names) before export.

## Captions
- Burn in captions for social video (most people watch without sound); add a caption file (SRT) for YouTube.
- Short lines (about 1-5 words for Shorts, up to 2 lines for long-form), high contrast, synced to speech.
- Keep text inside the **safe area**: on 9:16, stay away from the bottom fifth and the right edge where app buttons sit.
- Check names, brands and technical words by hand; automatic captions get them wrong.

## Audio (more important than picture)
- Clean dialogue first: remove noise and hum, cut mouth clicks, even out levels.
- Music sits well under speech (duck it when someone talks); no music with lyrics under narration.
- Delivery loudness: about -14 LUFS integrated with true peak at or below -1 dBTP is a safe target for YouTube and social.
- Use only licensed music and sound effects; note the licence for each track.

## Colour
- Correct first (exposure, white balance, matching shots), then grade (the look). Skin tones must look natural.
- Keep the same look across the whole video.

## Reframing and exports
- 16:9 long-form: 1920×1080 or 3840×2160. 9:16 Shorts, Reels, TikTok: 1080×1920. Keep the original frame rate (24, 25, 30 or 60).
- H.264 (or H.265) in MP4, AAC audio at 48 kHz. Export a master first, then platform versions.
- Reframing 16:9 to 9:16: keep the speaker's face and the important action in frame; recompose shot by shot, not one fixed crop.

## ffmpeg recipes (check paths and settings before running)
- Measure loudness: `ffmpeg -i in.mp4 -af loudnorm=print_format=summary -f null -`
- Normalise: `ffmpeg -i in.mp4 -af loudnorm=I=-14:TP=-1:LRA=11 -c:v copy out.mp4`
- Centre crop to 9:16: `ffmpeg -i in.mp4 -vf "crop=ih*9/16:ih,scale=1080:1920" -c:a copy out.mp4`
- Burn in captions: `ffmpeg -i in.mp4 -vf subtitles=captions.srt out.mp4`
- Trim without re-encoding: `ffmpeg -ss 00:01:05 -to 00:02:10 -i in.mp4 -c copy clip.mp4`

## Edit decision list
When you cannot edit the file yourself, hand over a table the editor or a script can follow: clip, in, out, on-screen text, B-roll or graphic, audio note.

## Checklist
- [ ] Opens with the strongest moment or the promise; no dead air at the start
- [ ] Silences, filler and repeats removed; no jarring cuts left unhidden
- [ ] Captions checked by hand and inside the safe area
- [ ] Dialogue clear; music ducked; about -14 LUFS, true peak at or below -1 dBTP
- [ ] Private data blurred; music and footage licensed
- [ ] Exported at the right size, frame rate and format for each platform

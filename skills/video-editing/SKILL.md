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

## Files and quality
- **Probe first.** Before any command, read the file: codec, resolution, frame rate, audio rate, length.
  `ffprobe -v error -show_entries stream=codec_name,width,height,r_frame_rate,sample_rate -show_entries format=duration -of compact in.mp4`
- **Copy when you can, encode once.** Changing only the container (MKV to MP4) or cutting roughly can use `-c copy`: fast and lossless. Every re-encode loses a little quality, so edit from the original or a high-quality master and encode the final file once.
- `-c copy` cuts only on keyframes, so the cut can land a second or two off. For exact cuts, re-encode.
- Quality is set by CRF (lower is better, bigger): about 18 for a master, 20-23 for delivery, 28 for quick previews. Slower presets give smaller files at the same quality. Hardware encoders (NVENC, VideoToolbox) are fast but lower quality.
- Flat animation and screen recordings: x264 `-tune animation` (animation) or `-tune stillimage` (slides) keeps edges clean.
- Colours look washed out or too dark after export: usually a colour-range or BT.709/BT.601 metadata mismatch. Compare the probe of input and output.
- Never overwrite the original: write to a new file name and do not add `-y` on paths you have not checked.
- Test on a short piece first (`-t 10`) or export one still frame, check it, then run the full export.

## ffmpeg recipes (tested; change file names and times)
- **Exact trim:** `ffmpeg -ss 00:01:05 -i in.mp4 -t 65 -c:v libx264 -crf 18 -c:a aac clip.mp4`
- **Fast rough trim:** `ffmpeg -ss 00:01:05 -to 00:02:10 -i in.mp4 -c copy clip.mp4`
- **Web and YouTube export:** `ffmpeg -i in.mp4 -c:v libx264 -preset slow -crf 20 -pix_fmt yuv420p -c:a aac -b:a 192k -ar 48000 -movflags +faststart out.mp4` (`yuv420p` plays everywhere; `+faststart` starts playback before the whole file loads)
- **Vertical by centre crop:** `ffmpeg -i in.mp4 -vf "crop=ih*9/16:ih,scale=1080:1920" -c:a copy out.mp4`
- **Vertical without cropping (bars):** `ffmpeg -i in.mp4 -vf "scale=1080:1920:force_original_aspect_ratio=decrease,pad=1080:1920:(ow-iw)/2:(oh-ih)/2" -c:a copy out.mp4`
- **Burn in captions:** `ffmpeg -i in.mp4 -vf subtitles=captions.srt -c:a copy out.mp4` (use an `.ass` file to keep caption styling)
- **Logo in the top right:** `ffmpeg -i in.mp4 -i logo.png -filter_complex "[0:v][1:v]overlay=W-w-40:40" -c:a copy out.mp4`
- **Fade in and out (12 s clip):** `-vf "fade=t=in:d=0.5,fade=t=out:st=11.5:d=0.5" -af "afade=t=in:d=0.5,afade=t=out:st=11.5:d=0.5"`
- **Music under the voice, ducking when someone speaks:**
  `ffmpeg -i voice.mp4 -i music.m4a -filter_complex "[0:a]asplit=2[voice][key];[1:a]volume=0.25[music];[music][key]sidechaincompress=threshold=0.05:ratio=8:attack=20:release=300[ducked];[voice][ducked]amix=inputs=2:duration=first:normalize=0[a]" -map 0:v -map "[a]" -c:v copy out.mp4`
- **Loudness, accurate (two passes):** first measure with `ffmpeg -i in.mp4 -af loudnorm=I=-14:TP=-1:LRA=11:print_format=json -f null -`, then put the measured `input_i`, `input_tp`, `input_lra`, `input_thresh` and `target_offset` into `loudnorm=I=-14:TP=-1:LRA=11:measured_I=..:measured_TP=..:measured_LRA=..:measured_thresh=..:offset=..:linear=true` with `-c:v copy -c:a aac -ar 48000`. One pass (`-af loudnorm=I=-14:TP=-1:LRA=11`) is fine for drafts.
- **Speed:** 2x is `-vf "setpts=0.5*PTS" -af "atempo=2.0"`; `atempo` takes 0.5 to 2.0, so chain it for more (`atempo=2.0,atempo=2.0`).
- **Check the result:** `ffmpeg -v error -i out.mp4 -f null -` prints nothing when the file is clean; `ffmpeg -ss 4 -i out.mp4 -frames:v 1 check.jpg` saves a still to look at.

*Some recipes and tips adapted from ffmpeg-video-editor (MIT) and ckorhonen/claude-skills video-editor (MIT).*

## Edit decision list
When you cannot edit the file yourself, hand over a table the editor or a script can follow: clip, in, out, on-screen text, B-roll or graphic, audio note.

## Checklist
- [ ] Opens with the strongest moment or the promise; no dead air at the start
- [ ] Silences, filler and repeats removed; no jarring cuts left unhidden
- [ ] Captions checked by hand and inside the safe area
- [ ] Dialogue clear; music ducked; about -14 LUFS, true peak at or below -1 dBTP
- [ ] Private data blurred; music and footage licensed
- [ ] Input probed first; original never overwritten; encoded once from the best source
- [ ] Exported at the right size, frame rate and format for each platform, and the output checked

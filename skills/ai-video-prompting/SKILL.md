---
name: ai-video-prompting
description: Making videos with generative AI models — choosing text-to-video, image-to-video, reference-to-video, lip sync or avatar models, writing shot prompts that keep characters and style consistent, planning clips into a full video, checking takes, costs, rights and disclosure. Use when creating AI-generated video clips, AI cartoon shorts, talking avatars or AI B-roll.
---

# AI video prompting

## Pick the right kind of model for each shot
- **Text-to-video:** a shot from words alone. Good for B-roll and establishing shots; least control.
- **Image-to-video:** animate an approved still (a style frame, a character on a background). Best for keeping the look.
- **Reference-to-video:** keeps a character the same from reference images. Use for recurring characters.
- **First and last frame:** you give the start and end picture, the model fills the motion. Best for controlled moves.
- **Lip sync / avatar:** a face or character speaks given audio. Keep it for talking shots.
- **Video edit, upscale, sound effects:** fix or finish clips instead of regenerating.
Clips are short (usually 4-30 seconds). Plan a video as many short shots joined in the edit, not one long generation.

## Plan before generating
1. Lock the script and the voice first (free local voices like Kokoro work well); every shot is timed to it.
2. Make a **character sheet** for each recurring character: a parts list (shape, colours, clothes, distinctive marks) and 2-3 approved reference images.
3. Make **style frames**: one approved still per location and light.
4. Shot list: shot number, duration, the spoken line it covers, subject, one action, camera, model type.

## Writing a shot prompt
One shot, one action. A prompt block has:
- **Subject:** the character, restated from the parts list every time ("a small round green plant in a terracotta pot, two leaf arms, big black eyes").
- **Action:** one clear goal ("leans toward the phone, then jumps back surprised"). Emotion through small actions (blink, lean, shoulders drop).
- **Camera:** shot size and move ("medium close-up, slow push-in").
- **Style and light:** the same words in every prompt ("flat 2D cartoon, bold outlines, warm afternoon light").
- **Continuity:** what must not change (screen direction, props in hand, time of day).
- **Avoid:** an exclusion list at the end (extra limbs, text, logos, realistic skin, camera shake).
When matching a reference look: write what to **preserve** (3 or more structural traits), what to **replace** (subject, brand, text) and what to **avoid** (the source's characters, logos, exact shots). Copy structure, never a creator's identity.

## Checking takes
Generate 2-4 takes of a shot and pick. Reject takes with:
- identity drift (face, colours or clothes change), extra or broken limbs, hands merging with props;
- wrong screen direction or a prop that jumps between hands;
- garbled text or logos (add text in the edit instead);
- motion that does not match the line it covers.
Fix one shot at a time; never regenerate everything for one bad shot.

## Assembling
Join clips in the edit to the locked voice, cut on action, add captions, music and sound, and level the audio (about -14 LUFS). Mix AI clips with animated or filmed shots when a shot needs exact timing, text or a consistent face.

## Costs
Models are paid per clip or per second, more for higher resolution and audio. Before generating: count the shots, takes and seconds, estimate the cost, and get approval. Start at low resolution for tests; render finals once.

## Rights and disclosure
- Check each model's terms for commercial use and who owns the output.
- Never generate a real person's face or voice without their consent; never imitate a known character or a creator's identity.
- On YouTube and most platforms, mark realistic AI video or voices as altered or synthetic content when uploading.

*Ideas adapted from inference-sh/skills ai-video-generation (MIT) and the learnprompt/goodcase 3D cartoon short workflow, rewritten for this library.*

## Checklist
- [ ] Script and voice locked; character sheets and style frames approved
- [ ] Each shot has one action, the character restated, the same style words and an avoid list
- [ ] Takes checked for identity drift, limbs, direction and text
- [ ] Cost estimated and approved before generating
- [ ] Rights checked; realistic AI marked for disclosure

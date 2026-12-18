---
name: explainer-animation
description: Making animated explainer and story videos — script to storyboard to animatic to animation, timing to the voiceover, animation principles, style frames, character animation and lip sync, AI-generated clips, choosing a tool (Remotion, Manim, After Effects, Rive, Lottie, Blender), and checking the render. Use when planning or producing animated videos, explainers, cartoons or animated Shorts.
---

# Explainer animation

## Pipeline (never skip a step)
1. **Script and voiceover.** Lock the words first; animation is timed to the voice. A scratch voice is fine for timing.
2. **Style frames.** 2-3 finished-looking stills that set colours, shapes, type and characters. Approve the look before animating.
3. **Storyboard.** One panel per shot: what we see, camera, on-screen text, the line being spoken, duration.
4. **Animatic.** Storyboard panels timed to the voiceover. This is where pacing is fixed, cheaply.
5. **Animation.** Block key poses, then in-betweens, then polish (easing, overlap, secondary motion).
6. **Sound and mix.** Music and sound effects support the action; voice stays clear.
7. **Render and review** at full size and on a phone.

## Visual explaining
- One idea per shot. Show the idea as a metaphor or a diagram the viewer can follow without the voice.
- Build complexity step by step: add one element at a time, remove what is no longer needed.
- Text on screen repeats the key word, not the whole sentence.
- Keep a consistent visual language: the same shape or colour always means the same thing.

## Timing
- Average speech is about 2.5 words per second; each shot lasts as long as its line plus a beat.
- Animate on the stressed word, not before it.
- Hold important moments long enough to read (a number, a label).
- Shorts: something moves in the first second; a new shot every 2-4 seconds, and inside each shot something new lands on its spoken word. Long explainers can hold shots longer.

## Principles that matter most
- **Easing:** nothing starts or stops instantly; ease in and out.
- **Anticipation and follow-through:** a small move before a big one; parts keep moving a little after the main stop.
- **Overlap and stagger:** elements arrive slightly apart, not all at once.
- **Squash and stretch, arcs:** for characters and bouncy objects; keep volume constant.
- **Staging:** one clear centre of attention; the eye should know where to look.

## Characters
- Design simple characters that read at phone size: clear silhouette, few details, big expressive eyes.
- Rig once (separate head, body, arms, mouth) and reuse.
- Lip sync: map speech sounds to a small set of mouth shapes (closed, open, wide, round, F/V, L) timed to the audio; acting (gestures, blinks, head moves) matters more than perfect mouths.

## Story videos with real events and people
- Historical people can be drawn as simple cartoon figures when the story treats them with respect. Living people are not drawn, voiced or imitated without their permission.
- Deaths and disasters are shown without bodies or gore; show the effect (empty street, a candle, a headline) instead.
- Check every fact in the script against a good source before animating it.

## AI-generated video
Text-to-video and image-to-video models (for example Veo, Kling, Seedance, Runway, Wan) can make short clips (usually 5-30 seconds).
- **Good for:** B-roll and establishing shots, animating an approved style frame (image-to-video), short transitions, sound effects for silent clips.
- **Weak at:** the same character looking the same across shots (use reference images, or animate the character yourself), readable text and logos, exact timing to a voiceover, long continuous scenes.
- **Workflow:** approve a still first, then animate it; generate a few takes and pick; never let a generated clip replace a locked storyboard beat without checking it says the same thing.
- **Costs money:** most models are paid per clip. Estimate the number of clips and cost and get approval before generating.
- **Rights and disclosure:** check each model's terms for commercial use; never generate a real person's face or voice without consent; on YouTube, mark realistic AI video or voice as altered or synthetic content when uploading.

## Choosing a tool
- **Code-based, repeatable, data-driven:** Remotion (React), Manim (maths and diagrams), HTML/canvas with GSAP. Good for series and templates.
- **Hand-crafted motion graphics and character work:** After Effects, Blender (3D or Grease Pencil 2D), Moho, Toon Boom.
- **Interactive or in-app:** Rive (state machines) or Lottie (exported from After Effects).
- **Short generated clips:** AI video models (see above), mixed with animated or filmed shots.
Check each tool's licence for commercial use (for example, Remotion is free only for small teams).

## Formats and render
- 16:9: 1920×1080 (or 3840×2160). 9:16: 1080×1920. Pick 24, 25 or 30 fps and keep it for the whole project.
- Safe areas: keep text and faces away from edges; on 9:16 avoid the bottom fifth and right edge.
- Export H.264 MP4 for delivery (`-pix_fmt yuv420p`, and x264 `-tune animation` for flat 2D art), plus a high-quality master.

## Checking the render
- Review contact sheets (one still every 2 seconds, and one per shot) at full size before rendering the final: look for empty, flat, overlapping or cut-off frames.
- Check for one-frame flashes and glitches after rendering (scrub or compare stills around every cut); nothing may flash more than three times per second.
- Watch the final file once on a phone with sound on and once with sound off.

## Rights
Use only original or licensed characters, music, fonts and footage. Never copy another studio's characters or exact style frames; being "inspired by" a look is fine, cloning it is not.

## Checklist
- [ ] Script and voiceover locked before animation starts
- [ ] Style frames approved; storyboard and animatic cover every line
- [ ] Every shot timed to the voice, with holds long enough to read
- [ ] Easing, overlap and one clear focal point in every shot
- [ ] Text and faces inside safe areas; readable on a phone
- [ ] All characters, music and fonts original or licensed; no living person drawn or voiced without permission
- [ ] AI clips approved for cost first, and realistic AI video or voice marked for disclosure
- [ ] Contact sheets reviewed and the final render checked for flashes

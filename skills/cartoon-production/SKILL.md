---
name: cartoon-production
description: Making cartoon videos and series for YouTube and social — choosing the style and engine (2D people stories, cartoon creature series, 2D characters in a 3D world, explainer reels, AI clips), series bibles, original characters, story beats with twists and comedy, cut-out rigs and lip sync, acting, camera, readability traps and frame checks. Use when planning or producing cartoon shorts, animated series or character videos.
---

# Cartoon production

## Choose the style for the story
| Story | Style that fits | Typical engine |
| --- | --- | --- |
| True stories, history, people and places | 2D people with acting and lip sync | a code animation engine such as my-puppetcast |
| Teaching: relationships, communication, work, money, habits | Simple adult people in everyday situations | marionet-grownups, or another 2D rig with elbows, hands and a full range of faces |
| Comedy and light lessons, recurring characters | Cartoon creatures or objects in a series | marionet-cartoonncat, or another 2D cut-out rig (code or After Effects) |
| Physical "how it happened" stories | Flat 2D characters in a painted 3D world | three.js or Blender with an ink outline pass |
| Quick ideas, numbers, steps | Stick figures, diagrams, kinetic text | explainer reel templates |
| Atmosphere, B-roll, impossible shots | Generated clips | AI video models (see ai-video-prompting) |
Mixing is fine: a puppetcast story can use a generated sky shot; a creature series can use a diagram reel. Pick per video, not per channel.

### "Cartoon" or "puppet"
- **Puppet, puppetcast:** `my-puppetcast`. Real history, biography and true stories told by a narrator or in the creator's own voice.
- **Cartoon, about people's lives:** `marionet-grownups`. Adults who get one everyday thing wrong and see why. Small gestures, readable faces.
- **Cartoon, funny or for all ages:** `marionet-cartoonncat`. Creatures and objects, big squash and stretch.
- Only "a video": choose from the table, say which one and why in one line, and go on.
- Before drawing, look for a show in that engine that already fits the topic and use its cast. A new show needs a yes first.
- An engine is not installed: give the storyboard and name the skill that would render it. Never replace it silently with another style.

### Adults who teach
- A situation in the first 3 seconds, the easy wrong answer, what it costs, the turn, better words to use, one line to remember.
- Act small: a look away says more than a jump. Show the listener's face.
- Couples and colleagues talk at a table: bodies behind it, hands on it, faces clear of the subtitles in both shapes.

## Series bible (for anything that recurs)
Characters (look, personality, want, flaw, catchphrase, voice), places, rules of the world, the tone, what every episode has (length, opening, the lesson card, ending), and episode ideas. Every new episode is checked against the bible.

## Original characters
- Silhouette first: recognisable as a black shape. Exaggerated proportions, a limited palette with bold accents, detail in shapes not texture.
- Design them so they read at phone size: big eyes, clear mouths, few details.
- Compare every new design with famous characters and change it if it is close (a yellow square with blue eyes is too close to a famous sponge).

## Story beats for short cartoons (45-70 s)
- **Hook:** the most surprising fact or moment in one line.
- **Setting:** who, where, what they want.
- **Escalation:** three or four beats, each bigger than the last.
- **Turn:** the twist. The lesson must come out of the twist, not from advice everybody already knows. Two turns beat one.
- **Payoff:** what changed, said or shown simply; a callback to the opening.
- **Last joke** or button line.
Comedy: deadpan contrast ("Luckily... Unluckily..."), a character who misunderstands, a running gag. Jokes from true facts age best. Never describe on screen what the viewer already sees. Fast story narration runs about 3-3.7 words per second; explainers slower.

## Cut-out rigs and lip sync
- A rig is a few full poses plus face parts: 3-6 mouth shapes (closed, open, wide, round, smile, frown), closed eyes for blinks, and 2-3 brow shapes.
- Lip sync from the voice: map sounds to mouth shapes; a character moves its mouth only on its own lines.
- AI image models can draw the poses and parts from one base image. Change one part per edit, check every edit against the base (colours drift, parts shift) and fix alignment before using them.

## Acting and camera
- Pose on meaning: shrug at the problem, point when explaining, thumbs up on a win. Hold a pose at least a second.
- Brows tell the arc: worried before the turn, bright after. Blink every 2-4 seconds.
- Every visual reaction lands on its word (0-3 frames before it).
- No dead holds: every held shot creeps (a slow push-in); a static hold reads as a frozen video. Impacts get a short shake that dies away.
- Cut on big changes of place or time; glide the camera otherwise.

## Readability traps (check every shot)
- Things can read as something darker or different: a swing with one rope reads as a hanging; a red flag with a yellow star reads as a real country's flag.
- Foreground props cut by the frame edge become blobs: make them recognisable or remove them.
- Signs and text in the world must stay readable in the scene's light.
- The character never stands behind text being read, and text never covers the face.

## Frame checks
Contact sheets (one still every 2 seconds) before the final render; after it, check every frame for black, white, frozen or one-frame flash frames, and check loudness. Lock picture timing before making the sound: a timing change means redoing the sound.

## Rights
Original characters, voices and stories only. Study other channels privately; never copy their scripts, characters, shots or names, and never name them in your videos.

*Ideas adapted from mromidev/claude-animated-shorts cartoon-3d-short, alisadiq-ai/favstash cartoon-character, arjun988/blender-skills cartoon-style (MIT) and the puppetcast workflow, rewritten for this library.*

## Checklist
- [ ] Style and engine chosen for this story
- [ ] Characters original, readable at phone size, checked against famous ones
- [ ] Twist carries the lesson; at least one joke lands
- [ ] Reactions on their words; no static holds; poses on meaning
- [ ] Readability traps checked; frames checked after render

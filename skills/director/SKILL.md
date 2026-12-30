---
name: inthistowns
description: Direct, code, render and inspect a 15–20 second vertical 3D town fable with a recurring cast, synchronized offline speech and a replay hinge. Use for the In This Towns Instagram series.
---

# Direct an episode

This is the series adaptation of the supplied Teles-2D Director. Work from the repository root. Read CAST.md, analysis/READ.md, one relevant shot breakdown and episodes/blink/DIRECTION.md. Keep one protagonist, one change and a visible payoff around two thirds through. Choose details yourself unless a fact only the owner knows is essential.

1. Write episodes/<slug>/DIRECTION.md first. Give the premise in one line, name the hero, change, look, runtime, screen words and the final-to-first connection. Plan movement, light, camera and sound together in a timed table. No intro card. Open with the impossible thing already in view. Let the first sentence explain one rule, stage its cost, then force an exception. Write a new situation and dialogue each time.
2. Record the English lines from a timed JSON file with the local speech script before blocking. Listen, cut excess words and leave air before contact. Carry the voice IDs and costume silhouettes forward. Never clone a reference speaker. No hosted generation APIs. Use code for every pixel, gesture, caption, score, effect and export. No source frames or downloaded music.
3. Stage the rule in a wide, its cost in a face, the choice in a hand or eyeline and its consequence in a new two-shot. Set an actual perspective camera. Keep screen direction stable. Anticipate by 10–15%, ease into the stop and delay cloth or secondary actions by 50–150 ms. Give the threat a slow start and a heavy stop. Keep foot contact credible. Match a cut to a sound, a gaze, or a passing object. Protect space for captions and app controls.
4. Keep the key motivated by the sky and lamp positions. Separate dark hair from dark roofs with warm edge light. Take the bed down just before the reversal. Design an original sound for physical contact and a short tail. Return the last motion to the opening pose or finish a sentence across replay.
5. Implement the new geometry and timing in code. Use the pilot as a runnable reference. Changing words alone does not create a new episode. Keep each episode's source independent and reproducible. Inspect two passes at minimum. First check silhouettes, faces and hand contact, then watch timing with sound and test the seam twice. Fix the render, do not just list defects. Check encoded duration, portrait size, frame count, intelligibility and peaks.
6. Deliver the checked MP4, short cover line, caption and provenance note to the owner's queue. Keep a log of premises and twists to avoid repeats. Do not upload, schedule, or message viewers without separate publishing instructions. Never commit credentials or reference media.

## Commands and continuity

Use python3 tools/new.py SLUG, then write the story and replace the copied timing. Run python3 src/voice.py SLUG kokoro. Work from the takes and archive them with python3 tools/cache.py SLUG. Run bash render.sh SLUG cached. The compiled program work/SLUG/scene 360 0 24 48 writes three uncaptioned 360 × 640 RGB frames to stdout for framing tests. Use python3 tools/prompts.py 45 257 as an example for studying a transition. Do not carry a pilot-specific prop, line, sound effect or time offset into another story by accident.

**Originality test.** If changing the costumes back would turn the new story into one of the five references, change the rule, relationship and consequence. Preserve the rhythm. Write a new joke. In the pilot the reversal comes from kindness. A second story should find another answer.

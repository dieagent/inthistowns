# How the five reels work

These are cinematic block-avatar comedies, visually close to Roblox machinima with fantasy VFX and occasional illustrated impact frames. The rendered pictures cannot establish which engine, generator or editing app was used. The squared limbs, large cylindrical heads, tiny face features and mitten hands keep silhouettes stable. Hair and fibers, polished metal, shallow focus, physically shaded fog and controlled parallax add a second scale of detail. A manga burst can replace the entire image for just a few frames.

## Reading the data

All five files are 720 × 1280. Use the picture clock below. The container can continue by roughly a tenth of a second after the last image. Read each shot page as a shared art direction paragraph plus the individual prompts. The 170 entries include continuous action beats, inserts and transitions. They are interpreted staging instructions, not a claim that the original timeline contained exactly 170 edits. Frame spans cover all 6,892 pictures. Treat cut boundaries and camera paths as estimates, especially inside strobes and fast motion.

|Clip and prompt book|FPS|Frames|First question|Mechanism and payoff|Replay|
|---|---:|---:|---|---|---|
|[43](43.md)|30|1203|Why does one person keep moving?|A survivor becomes a companion. A quiet challenge reverses who kneels.|Match the gait, with status changed.|
|[44](44.md)|30|1113|Why volunteer to share guilt?|The hero's plural pronoun proves loyalty. The baker's last emphasis transfers the risk to the king.|The opening cape returns in a cliffhanger.|
|[45](45.md)|24|1457|Did a tiny throw really miss?|Delay the explanation with an increasingly absurd flight. Show the same landmarks on return. The boss becomes the second projectile.|Repeat the delay line and warning. The narrator supplies the connective phrase.|
|[46](46.md)|24|1474|What is in those pockets?|One hand splits the world. Use the same close-up to imply worse, then pull out a very ordinary mitten.|Repeat the walk and fold the last clause into the first.|
|[48](48.md)|24|1645|Who should actually run?|Start inside a threat, let even the sun flee. The general circles back, then the set itself runs away.|Restore props in reverse scale order. The guard's plea makes the first question funny again.|

## The recurring performances

The hero is named approximately “Ren” by ear in two English voiceovers. Spelling is uncertain. Brown hair sweeps high over one side. Small pale eyes sit below straight dark brows. A thin yellow stalk projects from the mouth like a pointer. A bright red scarf, small gold bell, heavy green yarn and exaggerated brown pocket openings are recognition cues in long shots. His torso barely reacts when the set breaks. Keep the eyeline almost horizontal. Reserve an eye flash or lowered chin for the switch in control.

The baker has darker skin, a puffy white cap, textured off-white clothes, apron and belt. He starts physically lower or isolated, mouth round and eyes open. He finishes on the hero's plane. The king is geometric, jeweled and frontal. Guards carry repeated shapes and change in rows. The ice ruler is much more sculpted, with frost white beard, pale eyes and fur. The shield officer is mobile only in the face at first, then entirely airborne. The general is defined by moustache, plume, gold trim and huge eye whites. Each antagonist starts high in frame and becomes the main source of frantic movement.

## Blocking and lens choices for the next director

- Open with the visual contradiction by the first spoken noun. At thumbnail size a tiny still figure and a huge moving one must read before the caption does. The opening rule sometimes arrives late, as in 48.
- Set the camera near boot level for power, just below eyes for the calm reply, behind a shoulder to prove geographic scale. Keep a repeated vertical or a trajectory through large scale changes. Ease the approach, hold the reply, cut on movement. Avoid constant shake. Try a 45–60 degree vertical field for conversation and 60–75 for looming figures. These are starting values, not measured lenses.
- Make a point of contact fill the crop. Preload for 3 frames, compress for 1–2, let material lag for 2–4, then show what changed from farther back. Use outlined ink or a single glow pulse sparingly. Prefer a dark lid wipe to aggressive alternating flashes.
- Give the spoken keyword a cream or brass serif with dark outline. Subjects and captions trade the center. Keep the line short and lift it clear of controls. Most shots work without reading.
- Retain cause and cost when shortening. For 15 seconds use the first 2 for the condition, 2–5 for visible proof, 5–9 for the one choice, 9–13 for the reversal and 13–15 for its emotional answer and return. If expanding to 20, spend the extra five on a second consequence and a silent reaction.

## Sound direction

A centered, close English voice establishes the rule. A much deeper projected authority and the hero's almost casual replies carry opposing energies. The recurring bed has a gritty pitch-bending brass or synth lead, dense low impact and dry snapping backbeat. The mix deliberately removes momentum around a tiny reply. Hear that around 25–29.6 s in 43, 23–29.5 s in 44, 6–9 and 34–38 s in 45, 15–20 s in 46 and the empty field exchange around 16–23 s in 48. Foot thumps, metallic ticks, a falling whistle or the last syllable cross a cut. A return to the loud bed rewards waiting. No specific recording, BPM, voice model or source software is assumed. Write fresh sound. The pilot uses new bass pulses and ticking that soften into struck tones when the gift appears.

## What the frame files mean

The CSVs contain zero-based frame number, seconds, mean Rec.709-weighted RGB luma, mean absolute channel change, histogram total variation and mono RMS in dBFS over the frame. Images were reduced to 108 × 192 and averaged into 27 × 48 cells. Palette distance uses 8 bins per channel. These are measurements of decoded pictures and mixed audio, not object labels or isolated music. A large change can mean a flash, so look at the neighboring shot descriptions. The prompts add the observed beat, relative progress and frame measurements programmatically. They do not infer a new facial pose for every single frame. Rebuild measurements with python tools/scan.py /path/to/private/originals. Keep the original filenames.

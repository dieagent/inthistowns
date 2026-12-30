# In This Towns

**[Watch the 15-second pilot](examples/blink.mp4)** · [Director skill](skills/director/SKILL.md) · [Cast](CAST.md) · [Shot and frame analysis](analysis/READ.md)

Kit has kept his eyes open for three days. Every blink brings a stone giant closer. A butterfly is about to ruin his plan.

This is a code-only animation studio for 15–20 second vertical fables. A C++ perspective renderer builds original geometry, moves the camera, poses the cast, shades surfaces and handles depth. Python generates the music and sound effects, composites light and type, and drives FFmpeg. No game client, external scene assets, generative video calls, paid TTS endpoint or API key is required. The source videos are excluded. The pilot uses simplified sculpted solids and stylized shading. It does not attempt fiber-by-fiber cloth, detailed lip sync or photorealistic rendering.

## Give this to your agent

> Read AGENTS.md and skills/director/SKILL.md. Direct one original 15–20 second Lantern Lane reel. Keep Kit recognizable. Check LEDGER.md for repeats. Write the direction sheet first, synthesize the lines using Kokoro and build an actual new scene in code. Check two passes with sound, the loop, and tools/check.py. Give me the vertical MP4 and caption draft. Save the new episode source. Leave publishing to me.

For an agent that discovers skills in .agents/skills, copy skills/director into .agents/skills/inthistowns in the working clone. Keep access to the entire repository. A standalone skill file cannot render without the stage, cast and episode files.

## Render from GitHub

Open **Actions → Render episode → Run workflow** and choose **blink** and **cached**. Download **episode** from the finished run. The workflow builds on a Linux CPU. It does not publish to Instagram. **Record pilot** is a separate voice-only workflow that makes fresh Kokoro clips when the pilot dialogue changes. The archived takes stay unchanged until you deliberately replace them.

## Render on Linux

Use Python 3.11 or 3.12, g++ with OpenMP, FFmpeg with libx264, unzip, and DejaVu Serif Bold. Run from the repository root.

```bash
sudo apt-get update
sudo apt-get install -y g++ ffmpeg fonts-dejavu-core unzip python3-venv espeak-ng
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
bash render.sh blink cached
```

The pilot voices are included in episodes/blink/takes.zip. The cached path works offline after setup. The output replaces examples/blink.mp4. For fresh English speech run the following instead of the last command.

```bash
pip install kokoro-onnx soundfile
bash render.sh blink kokoro
```

The first neural run retrieves the v1.0 weights and voice bank from [kokoro-onnx](https://github.com/thewh1teagle/kokoro-onnx/releases/tag/model-files-v1.0). Later runs use models/. See [Kokoro-82M](https://huggingface.co/hexgrad/Kokoro-82M) for model terms. The pilot uses am_michael, am_fenrir and bm_george. The master uses the eight stored takes made by [this speech run](https://github.com/dieagent/inthistowns/actions/runs/52820137618). For a rough offline timing test use bash render.sh blink flite on a build with the [Flite](https://github.com/festvox/flite) filter enabled. This fallback sounds different. The original music and effects are synthesized in episodes/blink/sound.py.

## Inspect a reference

Read [the breakdown](analysis/READ.md) and pick [giants](analysis/43.md), [traitor](analysis/44.md), [shield](analysis/45.md), [pockets](analysis/46.md) or [cannon](analysis/48.md). The five prompt books cover all pictures with 170 timed beats. Indexing starts at zero.

```bash
python3 tools/prompts.py 46 429
mkdir -p work
python3 tools/prompts.py all all > work/frame-prompts.jsonl
python3 tools/check.py blink
```

The complete expanded file is also included in [frame-prompts.jsonl.gz](analysis/frame-prompts.jsonl.gz). Decompress it with gzip -dc. The first command returns one JSON object with direction, local phase, brightness, motion proxy and mixed audio level. The second expands all 6,892 frame entries. Rebuild the Markdown pages with python3 tools/prompts.py after changing analysis/shots. No private video is needed for these commands.

## Make the next reel

1. Choose a fresh town rule and a payoff. Read [the pilot plan](episodes/blink/DIRECTION.md). Run python3 tools/new.py lantern to create an independent working copy without stale voice takes. Replace its plan and dialogue before rendering.
2. Each line is [start seconds, end seconds, voice ID, text]. Each caption is [start, end, phrase, gold emphasis]. Keep both arrays ordered. Record with python3 src/voice.py lantern kokoro and listen in work/lantern. Give a rushed line fewer words.
3. Block the episode in scene.cpp, reuse [the cast](src/cast.hpp) and build props in local coordinates. The camera uses Y up and forward toward negative Z. The actor's face looks along positive Z. Pose.at rotates around Y, then local X and local Z in radians. The renderer accepts a width divisible by 18 followed by optional frame indices. With no indices it must write every RGB24 frame to stdout.
4. Time score and foley in sound.py. Keep the duration in spec.json, emitted frame count and audio length synchronized. The template uses 24 fps, 360 frames. For 20 seconds change to 480 and direct those additional seconds. Set individual caption heights in src/render.py when a prop crosses the text.
5. Run bash render.sh lantern kokoro. Check the result and revise. Package the final takes with python3 tools/cache.py lantern. From then on bash render.sh lantern cached reuses those takes. Add POST.md and update [the ledger](LEDGER.md). Commit the episode folder and master.

## Backup

The ZIP is a snapshot of the working tree, including dotfiles and the finished master. Extract it first. To import into a new private GitHub repository from a fresh extracted copy, use bash tools/publish.sh OWNER/NEW-REPO with an authenticated GitHub CLI and Git identity. The script creates a new repo. It never force pushes. The existing dieagent/inthistowns repository already has the files on main.

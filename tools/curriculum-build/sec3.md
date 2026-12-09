## 3. AI lecture production

The school is not built around an AI avatar reading text. Software engineering students need to see code being written, diagrams, terminal commands, running applications and real demonstrations. Every lecture is therefore a screen-based visual lesson narrated in the instructor's cloned voice. An on-screen presenter is used only where it adds something (section 3.6).

Nothing is filmed and no lecture narration is recorded. The only recording is a one-off voice dataset used to build the clone (section 3.3).

Production has three components:

| Component | What it produces | Primary tools | Alternatives |
|---|---|---|---|
| AI video production | Finished lecture videos assembled from narration, visuals and demonstrations | Remotion (programmatic composition), FFmpeg | DaVinci Resolve or Kdenlive for manual assembly and polish; CapCut for quick edits and subtitles |
| AI voice production | Narration in the instructor's cloned voice | Chatterbox (open-source voice cloning, runs locally) | Piper (fine-tuned custom voice, fallback); Audacity for cleaning the voice dataset and final audio |
| AI visual production | Slides, diagrams, animations, code and terminal demonstrations, app walkthroughs | Excalidraw (diagrams), Canva (slides), Remotion components (animated diagrams and code), Playwright and VHS (scripted browser and terminal demonstrations) | OBS Studio for screen capture; Google Flow for occasional illustrative scenes |

### 3.1 Production pipeline

| Step | Stage | Tools | Output |
|---|---|---|---|
| 1 | Lesson content | Academy content assistant (Claude or OpenAI), instructor review | Script, learning objectives, examples, exercises (already in each module pack) |
| 2 | Script preparation | Lecture Studio | Script split into scenes; pronunciation dictionary for technical terms, code and acronyms |
| 3 | Narration generation | Chatterbox with the instructor's voice reference | Narration audio per scene |
| 4 | Narration refinement | Lecture Studio, Audacity | Problem sentences regenerated; pacing, emphasis and loudness corrected |
| 5 | Slides and diagrams | Canva, Excalidraw, Remotion components | Slides, architecture diagrams, ER diagrams, flowcharts |
| 6 | Code and terminal demonstrations | Playwright (browser), VHS (terminal), Monaco editor animations; OBS for anything that cannot be scripted | Screen-based demonstrations, captured without voice |
| 7 | Illustrative scenes (optional) | Google Flow | Short concept visuals for lesson introductions |
| 8 | Video composition | Remotion; DaVinci Resolve or Kdenlive for manual fixes | Narration, visuals, demonstrations, captions and transitions synchronised |
| 9 | Encoding | FFmpeg | Adaptive streaming files (HLS), captions, transcript |
| 10 | Review | Instructor and technical reviewer | Technical accuracy, narration quality, accessibility |
| 11 | Publish | Course builder | Lesson live in the course player |

### 3.2 Pilot first, then automate

There are roughly 150 lessons across Programme A. Building each one by hand in Canva and a video editor does not scale, and every change to a code example would mean re-editing a video. Production therefore runs in two phases:

- **Phase 1: pilot (Module 01, 12 lessons).** Use the manual tools (Canva, Excalidraw, OBS, DaVinci Resolve or Kdenlive) with Chatterbox narration. This settles the visual style, the narration quality and how long a lesson takes to produce.
- **Phase 2: scale (Modules 02-08).** Move the settled style into Remotion templates so lessons render from the lesson package (script, storyboard, code, narration). Code and terminal demonstrations are scripted with Playwright and VHS, so a corrected example is re-rendered instead of re-recorded.

### 3.3 Cloning the instructor's voice

Voice cloning still needs clean reference audio of the instructor speaking. This is a one-off voice dataset, not lecture recording:

- **Zero-shot clone (Chatterbox):** a short, clean reference clip (well under a minute) is enough to start; a few minutes of varied speech gives more consistent results.
- **Fine-tuned voice (Piper or similar):** roughly 1-3 hours of clean, varied speech read from prepared scripts, including technical vocabulary.
- Record the dataset in a quiet room with one good microphone and the same setup throughout. Clean it in Audacity (noise reduction, consistent levels) before use.

**Voice tool assessment:**

| Tool | Clones your voice | Fit |
|---|---|---|
| Chatterbox | Yes, from a voice reference | First choice. Runs locally, no per-minute charges, open-source licence. Its audio carries an inaudible watermark identifying it as generated. |
| Piper | Only by training a custom voice on your dataset | Fallback if Chatterbox quality is not good enough for long lectures. The current repository is GPL-licensed. |
| Kokoro | No (preset voices only) | Not suitable: it cannot speak in your voice. |
| Audacity | Not a TTS tool | Cleaning the voice dataset and final narration audio. |
| Commercial cloning services | Yes | Excluded by the earlier "no commercial voice API" decision. |

Chatterbox keeps that decision intact: no commercial voice API is needed.

**Safeguards:**

- Store the voice reference, any fine-tuned model and the dataset privately; only the Lecture Studio may use them.
- State on the course pages that lectures are narrated with an AI-generated version of the instructor's voice.
- Log every generated narration (script version, model version, reviewer).

### 3.4 Screen demonstrations without recording yourself

The instructor does not appear on camera and does not narrate live. Demonstrations are captured as silent screen footage and narrated afterwards with the cloned voice:

- **Browser and application walkthroughs:** Playwright scripts drive the app at a readable pace and record the screen.
- **Terminal sessions:** VHS renders a terminal session from a script file, so commands, typing speed and output are exactly reproducible.
- **Code being written:** animated in Remotion or a Monaco-based player from the lesson's code files.
- **Anything that cannot be scripted:** captured with OBS Studio as screen-only footage, no microphone.

### 3.5 Licences to confirm before commercial use

Free does not mean unrestricted commercial use. Confirm each of these against the current terms before launch:

| Tool | What to check |
|---|---|
| Chatterbox | Licence of the code and model weights for commercial narration |
| Piper | GPL terms (affect distributing the software, not the audio it generates) and the licence of any base voice used |
| Remotion | Free for individuals and very small companies; a company licence is needed once the team grows past the free threshold |
| Canva | Licence terms for template elements used in a paid course |
| CapCut | Terms covering commercial use of exported videos and uploaded content |
| Google Flow | Commercial use of generated clips, and credit limits |
| HeyGen, Synthesia | Free tiers add watermarks and limit length; paid plan needed for any published use |

### 3.6 AI presenter (limited use)

HeyGen or Synthesia can produce a talking presenter using a digital version of the instructor. Use it only for short pieces where a face helps: the programme welcome video, module introductions and the sales page. Never use it for technical teaching content. Free tiers are watermarked and length-limited, so this needs a paid plan or can wait until after launch.


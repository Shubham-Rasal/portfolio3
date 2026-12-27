---
title: "Making a Video Editor Fast: It Was Mostly Not the Video"
date: 2026-12-27
cover: ./covers/making-sam-fast.webp
coverAlt: "A hot-air balloon dropping sandbags as it climbs, trailing a long strip of film"
tags:
  - devlog
  - performance
  - systems
---

[SAM](https://samedits.dev) is my desktop video editor. You say what you want, an agent makes the cuts, and there is a timeline for when you want to do it by hand. It is Electron, React and Remotion, with ffmpeg and Whisper underneath.

I pointed Claude Code at it with one instruction: make it very fast, and benchmark before and after on a realistic video.

You would expect the answer to be about video: decoding, encoding, codecs. One part was. The rest was the app redoing work it had already done.

## A realistic video

The test project is an 18-minute talk with its pauses cut out: **15:18 long, 305 video clips, 268 audio clips and 791 word-timed captions**, plus b-roll, music, colour grades and crossfades. Short demo projects hide every problem below.

A script opens the production build and does what an editor does: open, zoom, split, trim, undo, drag, scrub, play, and let the agent make 20 changes. Old and new builds take turns, because the same Mac runs other work and timings drift.

| | Before | After |
|---|---|---|
| Split a clip | 30 ms | 16 ms |
| Trim | 39 ms | 16 ms |
| Undo | 28 ms | 15 ms |
| Jump to the next cut | 31 ms | 8 ms |
| Waveform after a split | 75 ms | 14 ms |
| First waveforms after opening | 1.4 s | 0.7 s |
| Waveforms after zooming in | 1.4 s | already there |
| One change by the agent | 32 ms | 14 ms |
| Export 30 s of the full project | 76 s | 25 s |

*An M4 Pro Mac. The editing rows are medians of three or four runs each. The export row is the average of two runs each.*

One caveat on the export. When other programs were already using every core, the difference disappeared: both versions took 43 to 50 seconds for a 10-second stretch. The export is only faster if there is some computer left to be faster with.

## 1. Every edit wrote the whole project to text

To know whether there was anything to save, the app did this on every change:

```ts
const current = JSON.stringify({ spec, timelineZoom, aspectRatio /* … */ });
const unsaved = current !== lastSaved;
```

That is the entire edit, every clip and every word of every caption, turned into a string to answer a yes or no question. But the edit is immutable: a change makes a new object, and undo brings back the old one. So comparing the objects is enough.

```ts
const unsaved = spec !== lastSaved.spec || timelineZoom !== lastSaved.timelineZoom /* … */;
```

## 2. Everything was new, so everything was redrawn

React can skip a clip whose props did not change. Here they always changed. A clean-up step rebuilt all 791 captions on every edit, and each clip got a fresh callback on every render. Moving the playhead redrew the timeline.

The fix is boring: an item that did not change keeps its object, and callbacks are stable. There is now a test that moves the playhead over 200 clips and expects zero of them to render.

## 3. Splitting a clip started ffmpeg

Waveforms were cached by clip: file, start, end, number of bars. Split a clip and you have two clips nobody has seen before, so ffmpeg runs twice to measure audio it measured a second ago.

Loudness belongs to the file, not to the clip. Now each file is measured once, in two-minute parts, 100 values per second. Every clip draws from that. A split is just two views of the same array.

My first version of this made opening a project slower, at about 3 seconds instead of 1. Measuring whole files is more work up front than measuring the visible clips, and it ran three parts at a time. Using half the cores brought it under a second. I only noticed because I ran the benchmark again after I thought I was done.

## 4. The playhead dragged the project along

The agent reads the timeline through a small local server in the main process. The editor kept it current by sending the whole edit across, and one of the triggers was the playhead. So while you were watching, it was copying the entire project over IPC several times a second.

Now the edit goes across only when it changes. The playhead goes on its own, as a few bytes.

## 5. The export that got faster, and then didn't

Export used a real `<video>` element in headless Chrome, seeking to each frame. Remotion's `OffthreadVideo` pulls the frame out of the file instead. Drawing on the GPU and a lighter x264 preset helped too. On a 20-second slice of the project, this went from 15 to 56 frames per second.

Then came the full project, and it was back at 13. No better than the old export.

<figure>
  <svg viewBox="0 0 480 220" role="img" aria-label="Frames exported per second. 20-second slice: 15 with the old export, 56 with the new one. Full project: 13 with the old export, 13 with the new one, 36 when only nearby items are mounted." style="width:100%;max-width:600px;height:auto;display:block;">
    <text x="0" y="15" fill="currentColor" font-size="14" font-weight="600">20-second slice</text>
    <text x="152" y="41" text-anchor="end" fill="currentColor" font-size="14">Old export</text>
    <path d="M160 26 h71 a4 4 0 0 1 4 4 v14 a4 4 0 0 1 -4 4 h-71 z" fill="currentColor" fill-opacity="0.35"><title>Old export: 15 frames per second</title></path>
    <text x="242" y="42" fill="currentColor" font-size="14" font-weight="600">15</text>
    <text x="152" y="69" text-anchor="end" fill="currentColor" font-size="14">New export</text>
    <path d="M160 54 h276 a4 4 0 0 1 4 4 v14 a4 4 0 0 1 -4 4 h-276 z" fill="#2a78d6"><title>New export: 56 frames per second</title></path>
    <text x="447" y="70" fill="currentColor" font-size="14" font-weight="600">56</text>
    <text x="0" y="110" fill="currentColor" font-size="14" font-weight="600">Full project</text>
    <text x="152" y="136" text-anchor="end" fill="currentColor" font-size="14">Old export</text>
    <path d="M160 121 h61 a4 4 0 0 1 4 4 v14 a4 4 0 0 1 -4 4 h-61 z" fill="currentColor" fill-opacity="0.35"><title>Old export: 13 frames per second</title></path>
    <text x="232" y="137" fill="currentColor" font-size="14" font-weight="600">13</text>
    <text x="152" y="164" text-anchor="end" fill="currentColor" font-size="14">New export</text>
    <path d="M160 149 h61 a4 4 0 0 1 4 4 v14 a4 4 0 0 1 -4 4 h-61 z" fill="#2a78d6"><title>New export: 13 frames per second</title></path>
    <text x="232" y="165" fill="currentColor" font-size="14" font-weight="600">13</text>
    <text x="152" y="192" text-anchor="end" fill="currentColor" font-size="14">New, nearby only</text>
    <path d="M160 177 h176 a4 4 0 0 1 4 4 v14 a4 4 0 0 1 -4 4 h-176 z" fill="#2a78d6"><title>New, nearby only: 36 frames per second</title></path>
    <text x="347" y="193" fill="currentColor" font-size="14" font-weight="600">36</text>
    <path d="M160 22 V80 M160 117 V203" stroke="currentColor" stroke-opacity="0.4" fill="none"></path>
  </svg>
  <figcaption>Frames exported per second. Higher is better.</figcaption>
</figure>

The slice had hidden the real cost. For every frame, React was evaluating all 305 clips, 268 sounds and 791 captions to find the few on screen. So now only the items near the current frame are mounted, in three-second windows:

```ts
const index = Math.floor(useCurrentFrame() / WINDOW_FRAMES);
const visible = items.filter((it) => isInFrameWindow(it.from, it.duration, index));
```

That took the full project from 13 to 36. It is also why the benchmark has to be a real project. The slice alone said the job was done.

One surprise: the old export was not only slower, it showed wrong frames. Of 117 exported frames checked against the source, 37 were not the frame they should have been, some off by nine or more. With the new export 11 were off, each by a single frame.

## 6. The agent kept asking the same question

While editing, the agent transcribes a file or looks for its silences, then a few messages later asks again. Each time, Whisper or ffmpeg started from zero. On this talk that was about 12 seconds for the transcript and 2 for the silences.

The answers are now kept on disk, by file and request. Asking again takes under a tenth of a second. The first time is not faster at all.

## What did not work

- **Hardware encoding.** No faster than the lighter x264 preset, with files more than four times larger.
- **More export workers.** Faster in three rounds out of four and much slower in the fourth. Not proven, so not shipped.
- **Tuning Whisper.** Flash attention gave the same words, no faster.
- **One very good number.** An early result said waveforms took 20 seconds to load. The script was waiting for placeholders that were off screen. The real figure was about 2 seconds.

And some things did not move because they were never the problem. Dragging a clip was already smooth, and playback nearly so.

## What I took from it

None of these fixes is clever. No worker threads, no Rust, no new codec. Most have the same shape: something was tied to the wrong thing. Waveforms to clips instead of files. Sync to the playhead instead of the edit. Render cost to the length of the project instead of what is on screen.

So before asking how to do the work faster, ask why it is being done again.

The change is [on GitHub](https://github.com/Shubham-Rasal/sam/pull/28), with the numbers.

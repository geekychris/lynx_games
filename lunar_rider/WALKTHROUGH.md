# lunar_rider: walkthrough

A short, replayable tour of `lunar_rider`: the title screen, starting a game and a little play. The script is
`walkthrough.inputs` (captions, input, checkpoints); this page is its written form.

1. **Title.** Wait for the log line `lr: title`.

   ![title](images/walkthrough/01-title.png)

2. **Start.** Press **A**. The game logs `lr: state=playing` and shows the lunar surface scrolling past.

   ![start](images/walkthrough/02-start.png)

3. **Play.** Hold **RIGHT** for 45 frames.

   ![play](images/walkthrough/03-play.png)

The captioned GIF is `images/walkthrough/walkthrough.gif`.

## Replay it

```sh
./lynx walkthrough lunar_rider            # replay, check the log and checkpoints
./lynx walkthrough lunar_rider --runs 2   # twice: every checkpoint hash must be identical
./lynx walkthrough lunar_rider --images --record   # regenerate images/ and the md5= hashes
```

Format and the DevBench **Watch walkthrough** button: lynxdev's `docs/WALKTHROUGHS.md`.

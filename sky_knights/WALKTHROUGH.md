# sky_knights: walkthrough

A short, replayable tour of `sky_knights`: the title screen, starting a game and a little play. The script is
`walkthrough.inputs` (captions, input, checkpoints); this page is its written form.

1. **Title.** Wait for the log line `sk: title`.

   ![title](images/walkthrough/01-title.png)

2. **Start.** Press **A**. The game logs `sk: start players` and shows the first wave of enemies.

   ![start](images/walkthrough/02-start.png)

3. **Play.** Hold **RIGHT** for 45 frames.

   ![play](images/walkthrough/03-play.png)

The captioned GIF is `images/walkthrough/walkthrough.gif`.

## Replay it

```sh
./lynx walkthrough sky_knights            # replay, check the log and checkpoints
./lynx walkthrough sky_knights --runs 2   # twice: every checkpoint hash must be identical
./lynx walkthrough sky_knights --images --record   # regenerate images/ and the md5= hashes
```

Format and the DevBench **Watch walkthrough** button: lynxdev's `docs/WALKTHROUGHS.md`.

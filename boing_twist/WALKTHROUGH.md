# boing_twist: walkthrough

A short, replayable tour of `boing_twist`: the title screen, starting a game and a little play. The script is
`walkthrough.inputs` (captions, input, checkpoints); this page is its written form.

1. **Title.** Wait for the log line `bt: screen=TITLE`.

   ![title](images/walkthrough/01-title.png)

2. **Start.** Press **A**. The game logs `bt: screen=SELECT` and shows the level-select screen.

   ![start](images/walkthrough/02-start.png)

3. **Play.** Hold **RIGHT** for 45 frames.

   ![play](images/walkthrough/03-play.png)

The captioned GIF is `images/walkthrough/walkthrough.gif`.

## Replay it

```sh
./lynx walkthrough boing_twist            # replay, check the log and checkpoints
./lynx walkthrough boing_twist --runs 2   # twice: every checkpoint hash must be identical
./lynx walkthrough boing_twist --images --record   # regenerate images/ and the md5= hashes
```

Format and the DevBench **Watch walkthrough** button: lynxdev's `docs/WALKTHROUGHS.md`.

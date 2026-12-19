# frank_the_frog: walkthrough

A short, replayable tour of `frank_the_frog`: the title screen, starting a game and a little play. The script is
`walkthrough.inputs` (captions, input, checkpoints); this page is its written form.

1. **Title.** Wait for the log line `frank: title`.

   ![title](images/walkthrough/01-title.png)

2. **Start.** Press **A**. The game logs `frank: state=playing` and shows the road with Frank at the bottom.

   ![start](images/walkthrough/02-start.png)

3. **Play.** Hold **RIGHT** for 45 frames.

   ![play](images/walkthrough/03-play.png)

The captioned GIF is `images/walkthrough/walkthrough.gif`.

## Replay it

```sh
./lynx walkthrough frank_the_frog            # replay, check the log and checkpoints
./lynx walkthrough frank_the_frog --runs 2   # twice: every checkpoint hash must be identical
./lynx walkthrough frank_the_frog --images --record   # regenerate images/ and the md5= hashes
```

Format and the DevBench **Watch walkthrough** button: lynxdev's `docs/WALKTHROUGHS.md`.

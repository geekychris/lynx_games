# miner_meteor: walkthrough

A short, replayable tour of `miner_meteor`: the title screen, starting a game and a little play. The script is
`walkthrough.inputs` (captions, input, checkpoints); this page is its written form.

1. **Title.** Wait for the log line `mm: title`.

   ![title](images/walkthrough/01-title.png)

2. **Start.** Press **A**. The game logs `mm: start` and shows level 1 with the keys to collect.

   ![start](images/walkthrough/02-start.png)

3. **Play.** Hold **RIGHT** for 45 frames.

   ![play](images/walkthrough/03-play.png)

The captioned GIF is `images/walkthrough/walkthrough.gif`.

## Replay it

```sh
./lynx walkthrough miner_meteor            # replay, check the log and checkpoints
./lynx walkthrough miner_meteor --runs 2   # twice: every checkpoint hash must be identical
./lynx walkthrough miner_meteor --images --record   # regenerate images/ and the md5= hashes
```

Format and the DevBench **Watch walkthrough** button: lynxdev's `docs/WALKTHROUGHS.md`.

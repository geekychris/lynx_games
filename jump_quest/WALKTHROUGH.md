# jump_quest: walkthrough

A short, replayable tour of `jump_quest`: the title screen, starting a game and a little play. The script is
`walkthrough.inputs` (captions, input, checkpoints); this page is its written form.

1. **Title.** Wait for the log line `jq: title`.

   ![title](images/walkthrough/01-title.png)

2. **Start.** Press **A**. The game logs `jq: start char=0` and shows level 1 with the first character.

   ![start](images/walkthrough/02-start.png)

3. **Play.** Hold **RIGHT** for 45 frames.

   ![play](images/walkthrough/03-play.png)

The captioned GIF is `images/walkthrough/walkthrough.gif`.

## Replay it

```sh
./lynx walkthrough jump_quest            # replay, check the log and checkpoints
./lynx walkthrough jump_quest --runs 2   # twice: every checkpoint hash must be identical
./lynx walkthrough jump_quest --images --record   # regenerate images/ and the md5= hashes
```

Format and the DevBench **Watch walkthrough** button: lynxdev's `docs/WALKTHROUGHS.md`.

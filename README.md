# Cutest Kitten Picture Showdown

[![make.fun · u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115](https://make.fun/badge/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115.svg)](https://make.fun/bounty/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115)
[![rank](https://make.fun/badge/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115/mift2609/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115/rank.svg)](https://make.fun/bounty/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115)
[![reward](https://make.fun/badge/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115/mift2609/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115/reward.svg)](https://make.fun/bounty/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115)

Entry for the [Cutest Kitten Picture Showdown](https://make.fun/bounty/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115) bounty on make.fun.

## The picture

An orange kitten sleeping curled up in a knitted blanket, bathed in warm
morning sunlight — the coziest little sunbeam nap you will see today.

## How it works

`main.py` (Python standard library only — no Pillow, no external fonts, no
network) finds the photo at `assets/kitten.jpg`, validates it, and copies it
to `/output/entry.png`, which is the file the bounty checker reads.

Validation checks:

- the file exists next to the script
- it starts with the JPEG SOI marker (`FF D8`) and ends with EOI (`FF D9`)
- size is at most 1,048,576 bytes
- dimensions are 1024×1024, parsed from the JPEG SOF marker with `struct`
  (no image library)

If any check fails, the script exits non-zero.

## Run it

```bash
python3 main.py
```

On success it prints the output path, byte size and dimensions, e.g.:

```
OK: .../assets/kitten.jpg -> /output/entry.png
size: 199038 bytes (limit 1048576)
dimensions: 1024x1024
```

## License

MIT — see [LICENSE](LICENSE).

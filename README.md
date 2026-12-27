# youtube-channel-kit

Small tools for YouTube creators. It needs Python 3 only. You do not need to install anything or use an API key.

## What it does

- Checks if a video title fits the 100-character limit.
- Builds a description from a title, a summary, chapters, and links.
- Formats chapter timestamps like `0:00 Intro`.
- Warns you if the description is longer than 5,000 characters.

## Use it

Check a title:

```bash
python3 channel_helper.py title "How I Edit Videos in 10 Minutes"
```

Build a description:

```bash
python3 channel_helper.py description \
  --title "How I Edit Videos in 10 Minutes" \
  --summary "A short guide to faster editing." \
  --links "https://example.com"
```

Use a chapters file, with one chapter on each line:

```
0 Intro
35 Editing setup
120 Export settings
```

```bash
python3 channel_helper.py description \
  --title "How I Edit Videos in 10 Minutes" \
  --summary "A short guide to faster editing." \
  --chapters-file chapters.txt
```

The first chapter must start at 0 seconds. This matches the YouTube rule for chapters.

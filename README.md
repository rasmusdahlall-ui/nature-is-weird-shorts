# Nature Is Weird – YouTube Shorts

Hosting for the video files of the "Nature Is Weird" Shorts channel (English, short fact-checked nature/animal facts).

- `generator/engine.py` – renderer (PIL + ffmpeg, 1080x1920, 30 fps, synthesized music)
- `generator/batch_*.py` – one script per daily batch (scripts, facts, art)
- `videos/YYYY-MM-DD/` – rendered Shorts, scheduled to YouTube via Metricool
- `LOG.md` – topics already used (never repeat a topic)

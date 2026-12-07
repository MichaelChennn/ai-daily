# Demo video (#75)

The 35-second demo for the ai-daily-digest listing on Agensi, made with [Remotion](https://www.remotion.dev).
Everything on screen comes from a real test run of the skill on 2026-12-07:
`src/data.json` (fetch output, the MAI Transcribe item and its quotes, the Decepticon precheck failure) and the screenshots in `public/`.

```bash
npm install
npm run studio    # preview in the browser
npm run render    # writes out/demo.mp4
```

Rendering uses Playwright's headless shell from `~/.cache/ms-playwright`; set `CHROMIUM` to use another browser.
Remotion is free for individuals and companies of up to three people.

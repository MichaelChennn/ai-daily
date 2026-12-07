import React from "react";
import {
  AbsoluteFill,
  Easing,
  Img,
  interpolate,
  Sequence,
  spring,
  staticFile,
  useCurrentFrame,
  useVideoConfig,
} from "remotion";
import data from "./data.json";
import { dark, fail, fonts, light, mark, pass } from "./theme";

// Scene starts and lengths, in frames at 30 fps.
const S = {
  intro: [0, 90],
  terminal: [90, 180],
  funnel: [270, 180],
  evidence: [450, 190],
  precheck: [640, 160],
  result: [800, 210],
  outro: [1010, 100],
} as const;
export const DURATION = 1110;

const clamp = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const;
const ease = Easing.bezier(0.22, 1, 0.36, 1);

/** Fades a scene in and out at its edges. */
const Scene: React.FC<{ len: number; children: React.ReactNode; bg?: string }> = ({ len, children, bg }) => {
  const f = useCurrentFrame();
  const opacity = interpolate(f, [0, 10, len - 10, len], [0, 1, 1, 0], clamp);
  return <AbsoluteFill style={{ opacity, background: bg }}>{children}</AbsoluteFill>;
};

/** 0 → 1 over `dur` frames starting at `at`, eased. */
const useIn = (at: number, dur = 18) => interpolate(useCurrentFrame(), [at, at + dur], [0, 1], { ...clamp, easing: ease });

const Rise: React.FC<{ at: number; children: React.ReactNode; style?: React.CSSProperties; dy?: number }> = ({
  at,
  children,
  style,
  dy = 24,
}) => {
  const p = useIn(at);
  return <div style={{ opacity: p, transform: `translateY(${(1 - p) * dy}px)`, ...style }}>{children}</div>;
};

const Mark: React.FC<{ size: number; color: string; draw?: number }> = ({ size, color, draw = 1 }) => {
  const seg = (i: number) => {
    const p = Math.min(1, Math.max(0, draw * 4 - i));
    return { pathLength: 1, strokeDasharray: 1, strokeDashoffset: 1 - p };
  };
  return (
    <svg viewBox="0 0 24 24" width={size} height={size} style={{ overflow: "visible" }}>
      <g fill="none" stroke={color} strokeWidth={2} strokeLinecap="round" strokeLinejoin="round">
        <path d="M7 3.5h10" {...seg(0)} />
        <path d="M5 7.5h14" {...seg(1)} />
        <rect x="3" y="11.5" width="18" height="9" rx="2" {...seg(2)} />
        <path d="M7 16h6" {...seg(3)} />
      </g>
    </svg>
  );
};

const Heading: React.FC<{ children: React.ReactNode; at?: number }> = ({ children, at = 4 }) => (
  <Rise at={at} style={{ position: "absolute", left: 160, top: 110, right: 160 }}>
    <div style={{ fontFamily: fonts.title, fontWeight: 500, fontSize: 64, color: light.ink, letterSpacing: -0.5 }}>
      {children}
    </div>
  </Rise>
);

const Sub: React.FC<{ children: React.ReactNode; at: number; top?: number }> = ({ children, at, top = 200 }) => (
  <Rise at={at} style={{ position: "absolute", left: 160, top, right: 160 }}>
    <div style={{ fontFamily: fonts.body, fontSize: 30, color: light.muted }}>{children}</div>
  </Rise>
);

// 1. Intro --------------------------------------------------------------------------------------

const Intro = () => {
  const f = useCurrentFrame();
  const draw = interpolate(f, [4, 44], [0, 1], { ...clamp, easing: ease });
  return (
    <Scene len={S.intro[1]}>
      <AbsoluteFill style={{ alignItems: "center", justifyContent: "center", flexDirection: "column", gap: 36 }}>
        <Mark size={150} color={light.ink} draw={draw} />
        <Rise at={22}>
          <div style={{ fontFamily: fonts.title, fontWeight: 700, fontSize: 104, color: light.ink, letterSpacing: -1 }}>
            AI Daily Digest
          </div>
        </Rise>
        <Rise at={36}>
          <div style={{ fontFamily: fonts.body, fontSize: 36, color: light.muted, textAlign: "center", lineHeight: 1.45 }}>
            Your agent writes the day's AI news from 43 official sources,
            <br />
            and checks every number against the original.
          </div>
        </Rise>
      </AbsoluteFill>
    </Scene>
  );
};

// 2. Agent session: the real fetch output of the 2026-12-07 test run ----------------------------

const Terminal = () => {
  const f = useCurrentFrame();
  const cmd = "/ai-daily-digest";
  const typed = cmd.slice(0, Math.max(0, Math.floor((f - 12) / 1.5)));
  const lines: string[] = data.fetch;
  const shown = Math.floor(interpolate(f, [62, 140], [0, lines.length], clamp));
  const visible = lines.slice(0, shown).slice(-11);
  const win = useIn(0, 16);
  const sent = f >= 40;
  const said = (at: number) => ({ opacity: interpolate(f, [at, at + 8], [0, 1], clamp) });
  const dot = (color: string) => <span style={{ color, marginRight: 14 }}>●</span>;
  return (
    <Scene len={S.terminal[1]}>
      <AbsoluteFill style={{ alignItems: "center", justifyContent: "center" }}>
        <div
          style={{
            width: 1500,
            height: 880,
            borderRadius: 20,
            background: dark.paper,
            boxShadow: "0 40px 80px rgba(22,26,21,.25)",
            transform: `translateY(${(1 - win) * 40}px) scale(${0.97 + win * 0.03})`,
            opacity: win,
            overflow: "hidden",
            fontFamily: fonts.mono,
            position: "relative",
          }}
        >
          <div style={{ display: "flex", alignItems: "center", padding: "20px 26px", borderBottom: `1px solid ${dark.line}` }}>
            <div style={{ display: "flex", gap: 10 }}>
              {[0, 1, 2].map((i) => (
                <div key={i} style={{ width: 14, height: 14, borderRadius: 7, background: "#3A3C41" }} />
              ))}
            </div>
            <div style={{ flex: 1, textAlign: "center", fontFamily: fonts.body, fontSize: 22, color: dark.muted, marginRight: 62 }}>
              Claude Code
            </div>
          </div>
          <div style={{ padding: "28px 44px", fontSize: 24, lineHeight: 1.55, color: dark.ink }}>
            {sent && (
              <div style={{ fontSize: 28, marginBottom: 22, color: dark.muted }}>
                <span>&gt; </span>
                <span style={{ color: dark.ink }}>{cmd}</span>
              </div>
            )}
            {sent && (
              <div style={{ ...said(44), fontFamily: fonts.body, fontSize: 27, marginBottom: 14 }}>
                {dot(dark.ink)}I'll write today's issue. First, the last day of posts from the 43 sources.
              </div>
            )}
            {sent && (
              <div style={{ ...said(54) }}>
                {dot(pass)}
                <span style={{ fontWeight: 600 }}>Bash</span>
                <span style={{ color: dark.muted }}>(uv run .claude/skills/ai-daily-digest/scripts/ai_daily.py fetch)</span>
              </div>
            )}
            <div style={{ marginLeft: 34, height: 11 * 37, overflow: "hidden" }}>
              {visible.map((l, i) => {
                const err = l.includes("ERROR");
                const last = l.startsWith("raw ");
                const text = err ? l.replace(/ERROR (.{0,34}).*?(\(\d.*\))$/, "ERROR $1…  $2") : l;
                return (
                  <div
                    key={l + i}
                    style={{
                      whiteSpace: "pre",
                      fontSize: 22,
                      color: err ? "#E0806F" : last ? dark.ink : "#9C9992",
                      fontWeight: last ? 600 : 400,
                    }}
                  >
                    <span
                      style={{
                        display: "inline-block",
                        width: 16,
                        height: 14,
                        marginRight: 20,
                        verticalAlign: "0.3em",
                        borderLeft: l.startsWith("issue") ? `2px solid ${dark.muted}` : "none",
                        borderBottom: l.startsWith("issue") ? `2px solid ${dark.muted}` : "none",
                      }}
                    />
                    {text}
                  </div>
                );
              })}
            </div>
            <div style={{ ...said(146), fontFamily: fonts.body, fontSize: 27, marginTop: 16 }}>
              {dot(dark.ink)}31 new candidates. Scoring each on importance, usefulness and novelty.
            </div>
          </div>
          {!sent && (
            <div
              style={{
                position: "absolute",
                left: 44,
                right: 44,
                bottom: 40,
                border: `1px solid ${dark.line}`,
                borderRadius: 12,
                padding: "18px 24px",
                fontSize: 30,
                color: dark.ink,
              }}
            >
              <span style={{ color: dark.muted }}>&gt; </span>
              {typed}
              <span style={{ opacity: Math.floor(f / 8) % 2 === 0 ? 1 : 0 }}>▍</span>
            </div>
          )}
        </div>
      </AbsoluteFill>
    </Scene>
  );
};

// 3. Funnel -------------------------------------------------------------------------------------

const rows = [
  [110, "posts fetched from 43 sources in the last day"],
  [57, "left after filters: too old, too few votes, not about AI"],
  [31, "not covered by an earlier issue"],
  [10, "picked on importance, usefulness and novelty"],
  [9, "passed every check against the originals"],
] as const;

const Funnel = () => {
  const f = useCurrentFrame();
  return (
    <Scene len={S.funnel[1]}>
      <Heading>From 110 posts to 9 items</Heading>
      <div style={{ position: "absolute", left: 160, top: 280, right: 160, display: "flex", flexDirection: "column", gap: 34 }}>
        {rows.map(([n, label], i) => {
          const at = 16 + i * 20;
          const p = interpolate(f, [at, at + 28], [0, 1], { ...clamp, easing: ease });
          const last = i === rows.length - 1;
          return (
            <div key={label} style={{ display: "flex", alignItems: "center", gap: 36, opacity: Math.min(1, p * 2) }}>
              <div
                style={{
                  width: 170,
                  textAlign: "right",
                  fontFamily: fonts.mono,
                  fontWeight: 600,
                  fontSize: 64,
                  color: last ? pass : light.ink,
                }}
              >
                {Math.round(n * p)}
              </div>
              <div style={{ flex: 1 }}>
                <div
                  style={{
                    height: 22,
                    width: `${(n / 110) * 100 * p}%`,
                    minWidth: 8,
                    borderRadius: 11,
                    background: last ? pass : light.ink,
                    opacity: last ? 1 : 0.85 - i * 0.12,
                  }}
                />
                <div style={{ fontFamily: fonts.body, fontSize: 28, color: light.muted, marginTop: 10 }}>{label}</div>
              </div>
            </div>
          );
        })}
      </div>
    </Scene>
  );
};

// 4. Evidence: numbers in the item, found in quotes from the source -----------------------------

// Page-text quotes carry footnote marks and spaces before punctuation ("64 languages 1 , with").
const clean = (s: string) => s.replace(/ \d+ ,/, ",").replace(/ ([,.])/g, "$1");

/** Renders `text` with `spans` highlighted; each span lights up at its own frame. */
const Marked: React.FC<{ text: string; spans: { s: string; at: number; color?: string }[] }> = ({ text, spans }) => {
  const f = useCurrentFrame();
  const parts: React.ReactNode[] = [];
  let rest = text;
  let key = 0;
  for (const sp of spans) {
    const i = rest.indexOf(sp.s);
    if (i < 0) continue;
    parts.push(rest.slice(0, i));
    const p = interpolate(f, [sp.at, sp.at + 12], [0, 1], { ...clamp, easing: ease });
    parts.push(
      <span
        key={key++}
        style={{
          backgroundImage: `linear-gradient(${sp.color ?? mark}, ${sp.color ?? mark})`,
          backgroundSize: `${p * 100}% 100%`,
          backgroundRepeat: "no-repeat",
          borderRadius: 4,
          padding: "0 2px",
        }}
      >
        {sp.s}
      </span>,
    );
    rest = rest.slice(i + sp.s.length);
  }
  parts.push(rest);
  return <>{parts}</>;
};

const card: React.CSSProperties = {
  background: light.card,
  borderRadius: 20,
  boxShadow: "0 1px 0 rgba(22,26,21,.06), 0 18px 40px rgba(22,26,21,.08)",
};

const Check: React.FC<{ at: number; ok?: boolean }> = ({ at, ok = true }) => {
  const f = useCurrentFrame();
  const { fps } = useVideoConfig();
  const s = spring({ frame: f - at, fps, config: { damping: 12 } });
  return (
    <div
      style={{
        width: 44,
        height: 44,
        borderRadius: 22,
        flex: "none",
        background: ok ? pass : fail,
        color: "white",
        display: "flex",
        alignItems: "center",
        justifyContent: "center",
        fontSize: 26,
        fontWeight: 600,
        transform: `scale(${s})`,
        fontFamily: fonts.body,
      }}
    >
      {ok ? "✓" : "✕"}
    </div>
  );
};

const Source: React.FC<{ host: string }> = ({ host }) => (
  <div style={{ fontFamily: fonts.mono, fontSize: 22, color: light.muted, marginBottom: 10 }}>{host}</div>
);

const Evidence = () => {
  const item = data.mai;
  const summary = item.summary.split(", and ranks first")[0] + ", and ranks first on FLEURS across 64 languages with an average WER of 4.5% …";
  const q = item.evidence.map((e) => clean(e.quote));
  const checks = [
    { s: "65 languages", q: q[0], at: 50 },
    { s: "23%", q: q[3], at: 82 },
    { s: "4.5%", q: q[2], at: 114 },
  ];
  return (
    <Scene len={S.evidence[1]}>
      <Heading>Every number needs a quote from the source</Heading>
      <Rise at={10} style={{ position: "absolute", left: 160, top: 260, width: 720 }}>
        <div style={{ ...card, padding: "40px 44px" }}>
          <Source host="microsoft.ai" />
          <div style={{ fontFamily: fonts.title, fontWeight: 700, fontSize: 40, lineHeight: 1.25, color: light.ink, marginBottom: 22 }}>
            {item.title}
          </div>
          <div style={{ fontFamily: fonts.body, fontSize: 28, lineHeight: 1.6, color: "#3A4037" }}>
            <Marked text={summary} spans={checks.map((c) => ({ s: c.s, at: c.at }))} />
          </div>
        </div>
      </Rise>
      <div style={{ position: "absolute", left: 960, top: 260, right: 160, display: "flex", flexDirection: "column", gap: 26 }}>
        {checks.map((c, i) => (
          <Rise key={c.s} at={c.at - 14} dy={30}>
            <div style={{ ...card, padding: "26px 30px", display: "flex", gap: 24, alignItems: "flex-start" }}>
              <div style={{ flex: 1 }}>
                <Source host="Quote · microsoft.ai" />
                <div style={{ fontFamily: fonts.body, fontSize: 25, lineHeight: 1.5, color: "#3A4037", fontStyle: "italic" }}>
                  “<Marked text={c.q} spans={[{ s: c.s, at: c.at }]} />”
                </div>
              </div>
              <Check at={c.at + 8} />
            </div>
          </Rise>
        ))}
      </div>
    </Scene>
  );
};

// 5. Precheck: the real failure from the test run, and its fix ----------------------------------

const Precheck = () => {
  const item = data.decepticon;
  const f = useCurrentFrame();
  const summary = item.summary.split(" and drives")[0] + " …";
  const fixed = f >= 100;
  const errors = ["'Apache-2.0' does not appear in the cited material", "number 2.0 does not appear in the cited material"];
  const quote = item.evidence.find((e) => e.quote.startsWith("License"))!.quote;
  return (
    <Scene len={S.precheck[1]}>
      <Heading>No quote, no item</Heading>
      <Sub at={10}>A program re-downloads every source and checks. The agent may add a quote or drop the item, never reword it.</Sub>
      <Rise at={14} style={{ position: "absolute", left: 160, top: 330, width: 1000 }}>
        <div style={{ ...card, padding: "36px 44px" }}>
          <Source host="github.com · BitterSecurity" />
          <div style={{ fontFamily: fonts.title, fontWeight: 700, fontSize: 38, color: light.ink, marginBottom: 18 }}>{item.title}</div>
          <div style={{ fontFamily: fonts.body, fontSize: 28, lineHeight: 1.6, color: "#3A4037" }}>
            <Marked
              text={summary}
              spans={[{ s: "Apache-2.0", at: 30, color: fixed ? "rgba(62,123,79,.25)" : "rgba(180,72,60,.22)" }]}
            />
          </div>
        </div>
      </Rise>
      <div style={{ position: "absolute", left: 160, top: 720, width: 1000, fontFamily: fonts.mono, fontSize: 24, lineHeight: 1.7 }}>
        {errors.map((e, i) => (
          <Rise key={e} at={34 + i * 8} dy={10}>
            <div style={{ color: fixed ? light.muted : fail, textDecoration: fixed ? "line-through" : "none" }}>precheck  {e}</div>
          </Rise>
        ))}
        <Rise at={108} dy={10}>
          <div style={{ color: pass, fontWeight: 600 }}>final check  all passed</div>
        </Rise>
      </div>
      <Rise at={70} dy={40} style={{ position: "absolute", left: 1220, top: 330, right: 160 }}>
        <div style={{ ...card, padding: "28px 30px" }}>
          <div style={{ display: "flex", justifyContent: "space-between", alignItems: "flex-start", gap: 20 }}>
            <div>
              <Source host="Quote added · github.com" />
              <div style={{ fontFamily: fonts.body, fontSize: 27, lineHeight: 1.5, color: "#3A4037", fontStyle: "italic" }}>
                “<Marked text={quote} spans={[{ s: "Apache-2.0", at: 86 }]} />”
              </div>
            </div>
            <Check at={100} />
          </div>
        </div>
      </Rise>
    </Scene>
  );
};

// 6. Result: the pages it writes ----------------------------------------------------------------

const shots = [
  { src: "screenshot-1-digest-light.png", label: "digest.html", from: 0 },
  { src: "screenshot-4-digest-dark.png", label: "digest.html · dark mode", from: 50 },
  { src: "screenshot-2-process.png", label: "process.html · scores and every check", from: 95 },
  { src: "screenshot-3-sources.png", label: "sources.html · all 43 sources and how often each was used", from: 145 },
];

const Result = () => {
  const f = useCurrentFrame();
  const win = useIn(4, 20);
  const current = [...shots].reverse().find((s) => f >= s.from)!;
  return (
    <Scene len={S.result[1]}>
      <Heading>Markdown, plus three pages you can share</Heading>
      <div
        style={{
          position: "absolute",
          left: 360,
          top: 230,
          width: 1200,
          height: 750,
          borderRadius: 18,
          overflow: "hidden",
          background: light.card,
          boxShadow: "0 40px 80px rgba(22,26,21,.22)",
          opacity: win,
          transform: `translateY(${(1 - win) * 50}px)`,
        }}
      >
        {shots.map((s, i) => {
          const next = shots[i + 1];
          const o =
            interpolate(f, [s.from, s.from + 12], [0, 1], clamp) *
            (next ? interpolate(f, [next.from + 12, next.from + 13], [1, 0], clamp) : 1);
          // The two digest shots share one scroll, so the light/dark crossfade lines up.
          const y = s.src.includes("digest")
            ? interpolate(f, [0, 95], [0, -40], clamp)
            : interpolate(f, [s.from, S.result[1]], [0, -30], clamp);
          return (
            <Img
              key={s.src}
              src={staticFile(s.src)}
              style={{ position: "absolute", inset: 0, width: 1200, height: 750, opacity: o, transform: `translateY(${y}px) scale(1.12)` }}
            />
          );
        })}
      </div>
      <div style={{ position: "absolute", top: 1000, left: 0, right: 0, textAlign: "center", fontFamily: fonts.mono, fontSize: 26, color: light.muted }}>
        {current.label}
      </div>
    </Scene>
  );
};

// 7. Outro --------------------------------------------------------------------------------------

const Outro = () => {
  const facts = ["English, Chinese or both", "No API key", "Free"];
  return (
    <Scene len={S.outro[1]}>
      <AbsoluteFill style={{ alignItems: "center", justifyContent: "center", flexDirection: "column", gap: 34 }}>
        <Rise at={2}>
          <Mark size={110} color={light.ink} />
        </Rise>
        <Rise at={8}>
          <div style={{ fontFamily: fonts.title, fontWeight: 700, fontSize: 88, color: light.ink }}>AI Daily Digest</div>
        </Rise>
        <Rise at={18}>
          <div style={{ fontFamily: fonts.mono, fontSize: 40, color: light.ink, background: light.card, borderRadius: 14, padding: "16px 30px" }}>
            /ai-daily-digest
          </div>
        </Rise>
        <Rise at={28}>
          <div style={{ display: "flex", gap: 40, fontFamily: fonts.body, fontSize: 30, color: light.muted }}>
            {facts.map((t, i) => (
              <span key={t}>
                {i > 0 && <span style={{ marginRight: 40 }}>·</span>}
                {t}
              </span>
            ))}
          </div>
        </Rise>
      </AbsoluteFill>
    </Scene>
  );
};

export const Demo = () => (
  <AbsoluteFill style={{ background: light.paper }}>
    <Sequence from={S.intro[0]} durationInFrames={S.intro[1]}>
      <Intro />
    </Sequence>
    <Sequence from={S.terminal[0]} durationInFrames={S.terminal[1]}>
      <Terminal />
    </Sequence>
    <Sequence from={S.funnel[0]} durationInFrames={S.funnel[1]}>
      <Funnel />
    </Sequence>
    <Sequence from={S.evidence[0]} durationInFrames={S.evidence[1]}>
      <Evidence />
    </Sequence>
    <Sequence from={S.precheck[0]} durationInFrames={S.precheck[1]}>
      <Precheck />
    </Sequence>
    <Sequence from={S.result[0]} durationInFrames={S.result[1]}>
      <Result />
    </Sequence>
    <Sequence from={S.outro[0]} durationInFrames={S.outro[1]}>
      <Outro />
    </Sequence>
  </AbsoluteFill>
);

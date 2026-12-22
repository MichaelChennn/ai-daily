// A model id as the reader sees it: "claude-opus-5-5" → "Claude Opus 5.5",
// "minimaxai/minimax-m3.1-flash" → "MiniMax M3.1 Flash", "gemini-3.5-flash-lite" → "Gemini 3.5 Flash Lite".
// Display only: data/ keeps the raw id. Words are capitalized by rule; BRANDS holds the names
// whose casing a rule cannot guess. A value that is not an id (such as "Claude") is kept as is.

const BRANDS: Record<string, string> = {
  minimax: "MiniMax",
  openai: "OpenAI",
  deepseek: "DeepSeek",
  gpt: "GPT",
  glm: "GLM",
  xai: "xAI",
}

export function modelName(id: string): string
export function modelName(id: string | null): string | null
export function modelName(id: string | null): string | null {
  if (!id) return id
  const name = id.split("/").pop()!
  if (!/^[a-z0-9.-]+$/.test(name)) return id
  const words: string[] = []
  for (const token of name.split("-")) {
    const last = words.at(-1)
    // "5-5" is version 5.5
    if (/^\d+$/.test(token) && last && /^\d+$/.test(last)) words[words.length - 1] = `${last}.${token}`
    else words.push(token)
  }
  return words
    .map((w) => BRANDS[w] ?? (/^([a-z]\d|\d)/.test(w) ? w.toUpperCase() : w.charAt(0).toUpperCase() + w.slice(1)))
    .join(" ")
}

// The site whose favicon stands for an edition in the ⓘ toolbar: the main issue (edited by Claude)
// and each beta by its slug. An edition missing here shows its initial.
const EDITION_HOSTS: Record<string, string> = {
  main: "claude.ai",
  minimax: "minimax.io",
  gemini: "gemini.google.com",
}

export const editionLogo = (slug: string): string | null =>
  EDITION_HOSTS[slug] ? `https://www.google.com/s2/favicons?domain=${EDITION_HOSTS[slug]}&sz=64` : null

// The site whose favicon stands for any model, by the first word of its id: a user's own issues
// can be edited by whichever agent ran the skill (lib/output.ts).
const MODEL_HOSTS: Record<string, string> = {
  claude: "claude.ai",
  gpt: "openai.com",
  o3: "openai.com",
  o4: "openai.com",
  gemini: "gemini.google.com",
  deepseek: "deepseek.com",
  qwen: "qwen.ai",
  minimax: "minimax.io",
  glm: "z.ai",
  kimi: "kimi.com",
  grok: "x.ai",
}

export function modelLogo(model: string | null): string | null {
  const host = MODEL_HOSTS[(model ?? "").split("/").pop()!.toLowerCase().split(/[-:._\s]/)[0]]
  return host ? `https://www.google.com/s2/favicons?domain=${host}&sz=64` : null
}

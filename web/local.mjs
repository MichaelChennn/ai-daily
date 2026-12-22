// @ts-check
// The local output (SITE_OUTPUT=local, #95): the ai-daily-digest skill builds its user's issues
// with this same site and the pages are opened from disk (file://). After the build, every link
// becomes relative and names its index.html, and the pages a folder of files has no use for go:
// the 404 pages, and a language without a single issue.
import { existsSync, readdirSync, readFileSync, rmSync, writeFileSync } from "node:fs"
import path from "node:path"
import { fileURLToPath } from "node:url"

/** `url` (absolute under the site's root) as `file` links to it. Both are paths from the root.
 * @param {string} url @param {string} file */
export function relative(url, file) {
  const [, page, rest] = /** @type {RegExpMatchArray} */ (url.match(/^([^?#]*)(.*)$/s))
  const target = page.endsWith("/") ? `${page}index.html` : page
  return path.posix.relative(path.posix.dirname(`/${file}`), target) + rest
}

/** @param {string} html @param {string} file */
export const relativeHtml = (html, file) =>
  html
    .replace(/(\s(?:href|src|data-other-href)=")(\/(?!\/)[^"]*)"/g, (_, attr, url) => `${attr}${relative(url, file)}"`)
    .replace(/(<meta http-equiv="refresh" content="\d+;\s*url=)(\/(?!\/)[^"]*)"/g, (_, attr, url) => `${attr}${relative(url, file)}"`)

/** @param {string} css @param {string} file */
export const relativeCss = (css, file) => css.replace(/url\((["']?)(\/(?!\/)[^)"']*)\1\)/g, (_, q, url) => `url(${q}${relative(url, file)}${q})`)

/** @param {string} dir */
const hasIssues = (dir) => existsSync(dir) && readdirSync(dir).some((name) => name.endsWith(".json"))

/** @returns {import("astro").AstroIntegration} */
export default function localOutput() {
  let data = ""
  return {
    name: "local-output",
    hooks: {
      "astro:config:done": ({ config }) => {
        data = fileURLToPath(new URL("data/", config.root))
      },
      "astro:build:done": ({ dir }) => {
        const out = fileURLToPath(dir)
        const drop = (/** @type {string[]} */ ...names) => names.forEach((n) => rmSync(path.join(out, n), { recursive: true, force: true }))
        drop("404.html", "404", "en/404.html", "en/404")
        const zh = hasIssues(path.join(data, "issues"))
        const en = hasIssues(path.join(data, "en", "issues"))
        if (zh && !en) drop("en")
        if (en && !zh) {
          drop("archive", "sources")
          writeFileSync(
            path.join(out, "index.html"),
            '<!doctype html><meta charset="utf-8"><title>AI Daily</title><meta http-equiv="refresh" content="0;url=/en/"><a href="/en/">AI Daily</a>\n',
          )
        }
        for (const entry of readdirSync(out, { recursive: true, withFileTypes: true })) {
          const rewrite = entry.name.endsWith(".html") ? relativeHtml : entry.name.endsWith(".css") ? relativeCss : null
          if (!entry.isFile() || !rewrite) continue
          const full = path.join(entry.parentPath, entry.name)
          const file = path.relative(out, full).split(path.sep).join("/")
          writeFileSync(full, rewrite(readFileSync(full, "utf8"), file))
        }
      },
    },
  }
}

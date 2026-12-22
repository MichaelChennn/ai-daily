// @ts-check
import { defineConfig } from "astro/config"

import localOutput from "./local.mjs"

// Where the site is served. The Pages workflow passes the address configure-pages reports;
// `deploy export` (npm run data) reads it too, for the feed's links. For a local preview of the
// build, use SITE_URL=http://localhost:8000/.
// SITE_OUTPUT=local builds a user's own issues to open from disk instead (local.mjs).
const local = process.env.SITE_OUTPUT === "local"
const siteUrl = new URL(local ? "http://localhost/" : process.env.SITE_URL ?? "https://michaelchennn.github.io/ai-daily/")

// https://astro.build/config
export default defineConfig({
  site: siteUrl.origin,
  base: siteUrl.pathname,
  trailingSlash: "always",
  integrations: local ? [localOutput()] : [],
  // The Chinese site at the root, the English one under en/ with the same pages.
  i18n: {
    locales: ["zh", "en"],
    defaultLocale: "zh",
    routing: { prefixDefaultLocale: false },
  },
})

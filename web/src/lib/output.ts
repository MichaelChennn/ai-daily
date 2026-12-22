/** Building a user's own issues to open from disk (the ai-daily-digest skill's `render`, #95), not
 * the website: SITE_OUTPUT=local, set by scripts/local_site.py. web/local.mjs makes the links relative. */
export const LOCAL = process.env.SITE_OUTPUT === "local"

import { Config } from "@remotion/cli/config";

Config.setVideoImageFormat("jpeg");
Config.setBrowserExecutable(
  process.env.CHROMIUM ?? `${process.env.HOME}/.cache/ms-playwright/chromium_headless_shell-1223/chrome-headless-shell-linux64/chrome-headless-shell`,
);

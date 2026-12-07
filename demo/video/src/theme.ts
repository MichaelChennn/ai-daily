import { loadFont as loadInter } from "@remotion/google-fonts/Inter";
import { loadFont as loadMono } from "@remotion/google-fonts/JetBrainsMono";
import { loadFont as loadSerif } from "@remotion/google-fonts/NotoSerif";

// Same tokens as web/src/styles/press.css (light and dark).
export const light = {
  paper: "#E8EBE3",
  card: "#F5F7F2",
  ink: "#161A15",
  muted: "#626A5E",
  line: "rgba(22,26,21,.10)",
};
export const dark = {
  paper: "#16171A",
  card: "#202226",
  ink: "#EDEBE6",
  muted: "#8E8B85",
  line: "rgba(237,235,230,.12)",
};
export const pass = "#3E7B4F";
export const fail = "#B4483C";
export const mark = "rgba(214, 186, 92, .38)";

export const fonts = {
  title: loadSerif("normal", { weights: ["500", "700"], subsets: ["latin"] }).fontFamily,
  body: loadInter("normal", { weights: ["400", "500", "600"], subsets: ["latin"] }).fontFamily,
  mono: loadMono("normal", { weights: ["400", "600"], subsets: ["latin"] }).fontFamily,
};

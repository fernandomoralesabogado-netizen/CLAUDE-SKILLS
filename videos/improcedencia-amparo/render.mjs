// Renderiza las 5 partes. Si existe public/voz/parteN.(mp3|wav|m4a), la integra como audio.
import { execFileSync } from "node:child_process";
import { existsSync, mkdirSync, renameSync } from "node:fs";

const BROWSER = process.env.REMOTION_BROWSER || "";
const soloParte = process.argv[2]; // opcional: "3" para renderizar solo la Parte 3
mkdirSync("salida", { recursive: true });

for (let n = 1; n <= 5; n++) {
  if (soloParte && String(n) !== soloParte) continue;
  const voz = ["mp3", "wav", "m4a"].map((e) => `voz/parte${n}.${e}`).find((f) => existsSync(`public/${f}`)) ?? null;
  const tmp = `salida/.tmp_parte${n}.mp4`;
  const final = `salida/Improcedencia_Amparo_Parte_${n}_de_5.mp4`;
  const args = ["remotion", "render", "src/index.ts", `Parte${n}`, tmp, "--codec=h264", "--crf=20"];
  if (voz) args.push(`--props=${JSON.stringify({ audio: voz })}`);
  if (BROWSER) args.push(`--browser-executable=${BROWSER}`);
  console.log(`Parte ${n}${voz ? ` con voz (${voz})` : " sin voz"}...`);
  execFileSync("npx", args, { stdio: "inherit" });
  // Propiedades del archivo: autoría y título.
  execFileSync("ffmpeg", ["-y", "-loglevel", "error", "-i", tmp, "-map_metadata", "-1", "-c", "copy",
    "-metadata", "artist=Mtro. FOMM", "-metadata", "author=Mtro. FOMM", "-metadata", "copyright=Mtro. FOMM",
    "-metadata", `title=Improcedencia del amparo. Parte ${n} de 5`, "-metadata", "comment=",
    "-fflags", "+bitexact", "-flags:v", "+bitexact", "-flags:a", "+bitexact", final]);
  renameSync(tmp, `${tmp}.done`);
  execFileSync("rm", ["-f", `${tmp}.done`]);
  console.log(`Listo: ${final}`);
}

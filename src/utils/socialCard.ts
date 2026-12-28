import fs from "node:fs/promises";
import { createRequire } from "node:module";
import init, { type CanvasKit, type FontMgr, type Image } from "canvaskit-wasm/full";

const [WIDTH, HEIGHT] = [1200, 630];
// The site's light-mode canvas and text: see public/globals.css.
const CANVAS = [232, 220, 199] as const;
const INK = [29, 26, 22] as const;
const MUTED = [92, 82, 68] as const;
const FONT_URL = "https://api.fontsource.org/v1/fonts/crimson-pro/latin-500-normal.ttf";

let engine: Promise<{ ck: CanvasKit; fonts: FontMgr; background: Image }> | undefined;

async function load() {
  const { resolve } = createRequire(`${process.cwd()}/`);
  const ck = await init({ locateFile: (file) => resolve(`canvaskit-wasm/bin/full/${file}`) });
  const res = await fetch(FONT_URL);
  if (!res.ok) throw new Error(`Social card font failed to load: ${res.status} ${FONT_URL}`);
  const fonts = ck.FontMgr.FromData(await res.arrayBuffer());
  if (!fonts) throw new Error(`Social card font could not be read: ${FONT_URL}`);
  return { ck, fonts, background: await drawBackground(ck) };
}

async function readImage(ck: CanvasKit, file: string) {
  const image = ck.MakeImageFromEncoded(await fs.readFile(file));
  if (!image) throw new Error(`Could not read image: ${file}`);
  return image;
}

/** The page background: woven cloth multiplied over pools of dried water. */
async function drawBackground(ck: CanvasKit) {
  const wash = await readImage(ck, "public/textures/canvas-wash.webp");
  const weave = await readImage(ck, "public/textures/canvas-weave.webp");
  const surface = ck.MakeSurface(WIDTH, HEIGHT)!;
  const canvas = surface.getCanvas();
  canvas.clear(ck.Color(...CANVAS));
  canvas.drawImage(wash, (WIDTH - wash.width()) / 2, 0);
  const paint = new ck.Paint();
  paint.setBlendMode(ck.BlendMode.Multiply);
  for (let y = 0; y < HEIGHT; y += weave.height()) {
    for (let x = 0; x < WIDTH; x += weave.width()) canvas.drawImage(weave, x, y, paint);
  }
  return surface.makeImageSnapshot();
}

/** Social preview card: an illustration on the site's canvas, with a title and optional line of text below. */
export async function renderCard({ title, line, coverPath }: { title: string; line?: string; coverPath?: string }): Promise<Uint8Array<ArrayBuffer>> {
  const { ck, fonts, background } = await (engine ??= load());
  const surface = ck.MakeSurface(WIDTH, HEIGHT)!;
  const canvas = surface.getCanvas();
  canvas.drawImage(background, 0, 0);

  let textTop = 0;
  if (coverPath) {
    const cover = await readImage(ck, coverPath);
    const art = cover.makeCopyWithDefaultMipmaps();
    const h = line ? 440 : 500;
    const w = (h * art.width()) / art.height();
    // Covers have white paper, so multiply them onto the canvas (as the site does).
    const paint = new ck.Paint();
    paint.setBlendMode(ck.BlendMode.Multiply);
    canvas.drawImageRectOptions(
      art,
      ck.XYWHRect(0, 0, art.width(), art.height()),
      ck.XYWHRect((WIDTH - w) / 2, 18, w, h),
      ck.FilterMode.Linear,
      ck.MipmapMode.Linear,
      paint
    );
    textTop = h + 14;
    paint.delete();
    art.delete();
    cover.delete();
  }

  // Largest size that fits on one line; the longest titles wrap onto two.
  for (let size = coverPath ? 56 : 80; ; size -= 2) {
    const builder = ck.ParagraphBuilder.Make(
      new ck.ParagraphStyle({
        textAlign: ck.TextAlign.Center,
        textStyle: {
          color: ck.Color(...INK),
          fontFamilies: [fonts.getFamilyName(0)],
          fontSize: size,
          heightMultiplier: 1.08,
          letterSpacing: size * -0.012,
        },
      }),
      fonts
    );
    builder.addText(title);
    if (line) {
      builder.pushStyle(
        new ck.TextStyle({ color: ck.Color(...MUTED), fontFamilies: [fonts.getFamilyName(0)], fontSize: 33, heightMultiplier: 1.3 })
      );
      builder.addText(`\n${line}`);
    }
    const para = builder.build();
    builder.delete();
    para.layout(WIDTH - 100);
    const lines = para.getLineMetrics().length;
    if (line || lines === 1 || size <= 42) {
      // Narrow a two-line title so the lines come out about even.
      if (!line && lines === 2) para.layout(para.getMaxIntrinsicWidth() * 0.6);
      canvas.drawParagraph(para, (WIDTH - para.getMaxWidth()) / 2, textTop + (HEIGHT - 10 - textTop - para.getHeight()) / 2);
      para.delete();
      break;
    }
    para.delete();
  }

  const image = surface.makeImageSnapshot();
  const bytes = image.encodeToBytes(ck.ImageFormat.JPEG, 86);
  image.delete();
  surface.dispose();
  if (!bytes) throw new Error(`Could not encode social card: ${title}`);
  return new Uint8Array(bytes);
}

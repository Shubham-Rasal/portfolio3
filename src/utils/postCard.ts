import fs from "node:fs/promises";
import { createRequire } from "node:module";
import init, { type CanvasKit, type FontMgr } from "canvaskit-wasm/full";

const [WIDTH, HEIGHT] = [1200, 630];
const PAPER = [245, 232, 213] as const;
const INK = [31, 41, 55] as const;
const FONT_URL = "https://api.fontsource.org/v1/fonts/source-serif-4/latin-600-normal.ttf";

let engine: Promise<{ ck: CanvasKit; fonts: FontMgr }> | undefined;

async function load() {
  const { resolve } = createRequire(`${process.cwd()}/`);
  const ck = await init({ locateFile: (file) => resolve(`canvaskit-wasm/bin/full/${file}`) });
  const res = await fetch(FONT_URL);
  if (!res.ok) throw new Error(`Social card font failed to load: ${res.status} ${FONT_URL}`);
  const fonts = ck.FontMgr.FromData(await res.arrayBuffer());
  if (!fonts) throw new Error(`Social card font could not be read: ${FONT_URL}`);
  return { ck, fonts };
}

/** Social preview card: the post's illustration on cream paper, with the title below it. */
export async function renderPostCard(title: string, coverPath?: string): Promise<Uint8Array<ArrayBuffer>> {
  const { ck, fonts } = await (engine ??= load());
  const surface = ck.MakeSurface(WIDTH, HEIGHT)!;
  const canvas = surface.getCanvas();
  canvas.clear(ck.Color(...PAPER));

  let textTop = 0;
  if (coverPath) {
    const cover = ck.MakeImageFromEncoded(await fs.readFile(coverPath));
    if (!cover) throw new Error(`Could not read cover image: ${coverPath}`);
    const art = cover.makeCopyWithDefaultMipmaps();
    const h = 500;
    const w = (h * art.width()) / art.height();
    // Covers have white paper, so multiply them onto the cream (as the site does).
    const paint = new ck.Paint();
    paint.setBlendMode(ck.BlendMode.Multiply);
    canvas.drawImageRectOptions(
      art,
      ck.XYWHRect(0, 0, art.width(), art.height()),
      ck.XYWHRect((WIDTH - w) / 2, 20, w, h),
      ck.FilterMode.Linear,
      ck.MipmapMode.Linear,
      paint
    );
    textTop = 516;
    paint.delete();
    art.delete();
    cover.delete();
  }

  // Largest size that fits on one line; the longest titles wrap onto two.
  for (let size = coverPath ? 48 : 72; ; size -= 2) {
    const builder = ck.ParagraphBuilder.Make(
      new ck.ParagraphStyle({
        textAlign: ck.TextAlign.Center,
        textStyle: {
          color: ck.Color(...INK),
          fontFamilies: [fonts.getFamilyName(0)],
          fontSize: size,
          heightMultiplier: 1.15,
        },
      }),
      fonts
    );
    builder.addText(title);
    const para = builder.build();
    builder.delete();
    para.layout(WIDTH - 100);
    if (para.getLineMetrics().length === 1 || size <= 36) {
      // Narrow a two-line title so the lines come out about even.
      if (para.getLineMetrics().length === 2) para.layout(para.getMaxIntrinsicWidth() * 0.6);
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

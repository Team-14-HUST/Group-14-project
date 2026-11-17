import fs from "node:fs/promises";
import { fileURLToPath } from "node:url";
import { FileBlob, PresentationFile } from "@oai/artifact-tool";

const input = fileURLToPath(new URL("../Nhóm 14-Đề tài 7-TT.pptx", import.meta.url));
const outputDir = fileURLToPath(new URL("./inspect/", import.meta.url));
await fs.mkdir(outputDir, { recursive: true });

const presentation = await PresentationFile.importPptx(await FileBlob.load(input));
const summary = await presentation.inspect({
  select: "$.slides[*]",
  include: [
    "id", "index", "layout", "title",
    "elements.id", "elements.kind", "elements.name", "elements.text",
    "elements.position", "elements.style",
  ],
});
await fs.writeFile(`${outputDir}/content.ndjson`, summary.ndjson);

const montage = await presentation.export({ format: "webp", montage: true, scale: 1 });
await fs.writeFile(`${outputDir}/montage.webp`, new Uint8Array(await montage.arrayBuffer()));

for (let i = 0; i < presentation.slides.length; i += 1) {
  const slide = presentation.slides.getItem(i);
  const png = await slide.export({ format: "png", scale: 1 });
  await fs.writeFile(`${outputDir}/slide-${i + 1}.png`, new Uint8Array(await png.arrayBuffer()));
  const layout = await slide.export({ format: "layout", detail: "full" });
  await fs.writeFile(`${outputDir}/slide-${i + 1}.layout.json`, await layout.text());
}

console.log(JSON.stringify({ slides: presentation.slides.length, outputDir }));

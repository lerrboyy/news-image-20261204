/**
 * news-image-20261204 — entry program.
 *
 * The poster itself (entry.png, 1024x1024 broadsheet of Friday 4 December
 * 2026 world news) is drawn by draw.py from the prose design spec and
 * checked visually. This program's job is purely deterministic delivery:
 * copy the repo's entry.png to the grader output directory, byte for byte,
 * so two runs produce byte-identical output.
 *
 * It never removes the output directory itself (the grader mounts it);
 * it only clears the directory's previous contents.
 */
import { copyFileSync, existsSync, mkdirSync, readdirSync, readFileSync, rmSync, statSync } from "node:fs";
import { join, resolve } from "node:path";

const OUTPUT_DIR = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
const SOURCE = resolve(import.meta.dirname, "entry.png");
const TARGET = join(OUTPUT_DIR, "entry.png");
const MAX_BYTES = 1024 * 1024;
const EXPECTED_WIDTH = 1024;
const EXPECTED_HEIGHT = 1024;

// PNG chunk CRC table (polynomial 0xEDB88320), built once at load.
const CRC_TABLE: number[] = Array.from({ length: 256 }, (_, n) => {
  let c = n;
  for (let k = 0; k < 8; k++) c = c & 1 ? 0xedb88320 ^ (c >>> 1) : c >>> 1;
  return c >>> 0;
});

function pngCrc(data: Buffer): number {
  let crc = 0xffffffff;
  for (const byte of data) crc = CRC_TABLE[(crc ^ byte) & 0xff] ^ (crc >>> 8);
  return (crc ^ 0xffffffff) >>> 0;
}

/**
 * Structural PNG validation: signature, IHDR dimensions, and a CRC check
 * over every chunk. Returns the IHDR width/height. Throws on any defect,
 * so a corrupt or wrong-sized poster can never reach /output silently.
 */
function validatePng(path: string): { width: number; height: number } {
  const buf = readFileSync(path);
  const signature = Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]);
  if (!buf.subarray(0, 8).equals(signature)) {
    throw new Error(`not a PNG file: ${path}`);
  }
  let offset = 8;
  let width = 0;
  let height = 0;
  while (offset + 12 <= buf.length) {
    const length = buf.readUInt32BE(offset);
    const type = buf.toString("ascii", offset + 4, offset + 8);
    const chunkEnd = offset + 8 + length + 4;
    if (chunkEnd > buf.length) throw new Error(`truncated PNG chunk ${type} in ${path}`);
    const storedCrc = buf.readUInt32BE(offset + 8 + length);
    const computedCrc = pngCrc(buf.subarray(offset + 4, offset + 8 + length));
    if (storedCrc !== computedCrc) {
      throw new Error(`PNG chunk ${type} CRC mismatch in ${path}`);
    }
    if (type === "IHDR") {
      width = buf.readUInt32BE(offset + 8);
      height = buf.readUInt32BE(offset + 12);
    }
    offset = chunkEnd;
    if (type === "IEND") break;
  }
  if (width === 0 || height === 0) throw new Error(`PNG missing IHDR in ${path}`);
  return { width, height };
}

function clearDirectoryContents(dir: string): void {
  if (!existsSync(dir)) {
    mkdirSync(dir, { recursive: true });
    return;
  }
  for (const entry of readdirSync(dir)) {
    rmSync(join(dir, entry), { recursive: true, force: true });
  }
}

function main(): void {
  if (!existsSync(SOURCE)) {
    throw new Error(`entry image missing: ${SOURCE}`);
  }
  // Validate the poster before copying: real PNG, all chunk CRCs intact,
  // exactly 1024x1024, and under the 1 MiB bounty cap.
  const { width, height } = validatePng(SOURCE);
  if (width !== EXPECTED_WIDTH || height !== EXPECTED_HEIGHT) {
    throw new Error(`entry.png must be ${EXPECTED_WIDTH}x${EXPECTED_HEIGHT}, got ${width}x${height}`);
  }
  const sourceBytes = statSync(SOURCE).size;
  if (sourceBytes > MAX_BYTES) {
    throw new Error(`entry.png is ${sourceBytes} bytes, over the ${MAX_BYTES} byte cap`);
  }
  clearDirectoryContents(OUTPUT_DIR);
  copyFileSync(SOURCE, TARGET);
  // Verify the copy itself: same bytes, same size, still a valid PNG.
  const copied = validatePng(TARGET);
  const bytes = statSync(TARGET).size;
  if (bytes !== sourceBytes || copied.width !== width || copied.height !== height) {
    throw new Error(`output verification failed: ${TARGET} differs from ${SOURCE}`);
  }
  console.log(`wrote ${TARGET} (${bytes} bytes, ${width}x${height}, PNG CRCs OK)`);
}

main();

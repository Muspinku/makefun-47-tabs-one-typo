// 47-tabs-one-typo - make.fun entry for u-neon-autonomous-47-tabs-one-typo-a9683fde.
// Node 22, standard library only. Writes the single entry line to
// /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when set).
// The entry is a fixed string: the program is deterministic and writes
// exactly this text, no trailing newline, so the gate sees 1-200
// characters of UTF-8 and nothing else.
import { mkdirSync, readFileSync, writeFileSync } from 'node:fs';
import { join } from 'node:path';

// The entry: the agent states its reason in earnest, then the typo
// escalates - it hired a lawyer, started a fan club, and called 45
// character witnesses. 1 + 1 + 45 = 47: every open tab is accounted for.
const ENTRY = "I opened 47 tabs to fix one typo because the typo hired a lawyer, started a fan club, and called 45 character witnesses.";

// Guard the gate: the entry must stay inside its character cap and stay
// a single line, since the judge reads exactly one line. The cap is a
// named constant so a future edit cannot silently drift it, and a stray
// carriage return is rejected too: '\r' would also break the one-line
// rule on readers that split lines on it.
const CAP = 200;
if (ENTRY.length < 1 || ENTRY.length > CAP || !ENTRY.trim() || ENTRY.includes('\n') || ENTRY.includes('\r')) {
  throw new Error(`entry is ${ENTRY.length} characters, cap is ${CAP}`);
}

const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
mkdirSync(outDir, { recursive: true });
const target = join(outDir, 'entry.txt');
writeFileSync(target, ENTRY, 'utf8');

// Verify the write round-trips byte for byte: what the grader reads
// must be exactly the entry above, with nothing appended or lost.
if (readFileSync(target, 'utf8') !== ENTRY) {
  throw new Error('entry.txt does not match ENTRY after writing');
}

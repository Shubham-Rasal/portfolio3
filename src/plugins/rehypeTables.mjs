/**
 * Lets wide tables scroll on their own, right-aligns columns of numbers, and turns an italic line right after a
 * table into a note that sits in the margin beside it.
 */
export default function rehypeTables() {
  return (/** @type {any} */ tree) => {
    const out = [];
    for (const node of tree.children) {
      const last = out.at(-1);
      if (node.type === "element" && node.tagName === "table") {
        alignNumbers(node);
        out.push(el("div", ["table-wrap"], [node]));
      } else if (last?.properties?.className?.[0] === "table-wrap" && isItalicLine(node)) {
        out.splice(-1, 0, el("aside", ["side"], node.children[0].children));
      } else if (!(last?.properties?.className?.[0] === "table-wrap" && isBlank(node))) {
        out.push(node);
      }
    }
    tree.children = out;
  };
}

const el = (/** @type {string} */ tagName, /** @type {string[]} */ className, /** @type {any[]} */ children) => ({
  type: "element",
  tagName,
  properties: { className },
  children,
});

const isBlank = (/** @type {any} */ node) => node.type === "text" && !node.value.trim();

const isItalicLine = (/** @type {any} */ node) =>
  node.tagName === "p" && node.children.length === 1 && node.children[0].tagName === "em";

const elements = (/** @type {any} */ node) => node.children.filter((/** @type {any} */ c) => c.type === "element");

/** @returns {string} */
const textOf = (/** @type {any} */ node) => node.value ?? (node.children ?? []).map(textOf).join("");

/** A column counts as numbers when most of its cells are a short value like "30 ms" or "1.2244". */
function alignNumbers(/** @type {any} */ table) {
  const rows = elements(table).flatMap(elements);
  const [head, ...body] = rows.map(elements);
  if (!head) return;
  for (let col = 1; col < head.length; col++) {
    const cells = body.map((row) => row[col]).filter(Boolean);
    const numeric = cells.filter((cell) => /^[~+\-−≈<>$]?\d[\d.,]*\s?\S{0,6}$/.test(textOf(cell).trim()));
    if (numeric.length <= cells.length / 2) continue;
    for (const cell of [head[col], ...cells]) cell.properties = { ...cell.properties, className: ["num"] };
  }
}

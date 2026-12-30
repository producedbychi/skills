// Sets the space between stacked text groups by their letters, not their line boxes.
// render_layout.py injects this into a layout that uses data-gap. For each element with
// data-gap="N", it sets margin-top so N pixels separate the lowest ink of the element above
// (a descender, a $ stem) from the highest ink of this one (a cap, an accent), whatever the
// line-height. Display type set under line-height 1 overflows its box, so box-based margins
// let tall letters touch the line above.
(() => {
  const ctx = document.createElement("canvas").getContext("2d");
  const cache = new Map();

  function measure(font, ch) {
    const key = font + "\u0000" + ch;
    if (!cache.has(key)) {
      ctx.font = font;
      cache.set(key, ctx.measureText(ch));
    }
    return cache.get(key);
  }

  function casing(ch, transform) {
    if (transform === "uppercase") return ch.toUpperCase();
    if (transform === "lowercase") return ch.toLowerCase();
    return ch;
  }

  // Top and bottom of the ink an element draws, in page pixels.
  function ink(el) {
    let top = Infinity;
    let bottom = -Infinity;
    const range = document.createRange();
    const walker = document.createTreeWalker(el, NodeFilter.SHOW_TEXT);
    for (let node = walker.nextNode(); node; node = walker.nextNode()) {
      const cs = getComputedStyle(node.parentElement);
      const font = `${cs.fontStyle} ${cs.fontWeight} ${cs.fontSize} ${cs.fontFamily}`;
      const text = node.data;
      for (let i = 0; i < text.length; i++) {
        if (/\s/.test(text[i])) continue;
        range.setStart(node, i);
        range.setEnd(node, i + 1);
        const box = range.getBoundingClientRect();
        if (!box.height) continue;
        // A text range's box is the font's ascent-to-descent area, so its top sits
        // fontBoundingBoxAscent above the baseline.
        const m = measure(font, casing(text[i], cs.textTransform));
        const baseline = box.top + m.fontBoundingBoxAscent;
        top = Math.min(top, baseline - m.actualBoundingBoxAscent);
        bottom = Math.max(bottom, baseline + m.actualBoundingBoxDescent);
      }
    }
    for (const media of el.querySelectorAll("img, svg, canvas, video")) {
      const box = media.getBoundingClientRect();
      top = Math.min(top, box.top);
      bottom = Math.max(bottom, box.bottom);
    }
    if (top === Infinity) {
      const box = el.getBoundingClientRect();
      return { top: box.top, bottom: box.bottom };
    }
    return { top, bottom };
  }

  function apply() {
    for (const el of document.querySelectorAll("[data-gap]")) {
      const prev = el.previousElementSibling;
      if (!prev) continue;
      const gap = parseFloat(el.dataset.gap);
      const now = ink(el).top - ink(prev).bottom;
      const margin = parseFloat(getComputedStyle(el).marginTop) || 0;
      el.style.marginTop = `${margin + gap - now}px`;
    }
  }

  const loaded = new Promise((done) =>
    document.readyState === "complete" ? done() : addEventListener("load", done)
  );
  Promise.all([loaded, document.fonts.ready]).then(() => {
    apply();
    apply(); // a second pass settles groups that an earlier margin moved
    document.documentElement.dataset.inkGaps = "set";
  });
})();

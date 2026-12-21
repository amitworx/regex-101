const text = "Ada Λόγος Мир 東京 42 ٤٢ 😀";

console.log(text.match(/\p{L}+/gu));
console.log(text.match(/\p{Script=Greek}+/gu));
console.log(text.match(/\p{Nd}+/gu));

// With the v flag, \p{RGI_Emoji} matches whole emoji, even multi-code-point ones.
console.log("hi 👍🏽 👨‍👩‍👧".match(/\p{RGI_Emoji}/gv));

// A Unicode-aware "word boundary" built from lookaround.
const word = (w) => new RegExp(`(?<![\\p{L}\\p{N}_])${w}(?![\\p{L}\\p{N}_])`, "gu");
console.log("café caf".match(word("caf")));

// Count graphemes with Intl.Segmenter rather than regex.
console.log([...new Intl.Segmenter().segment("é👨‍👩‍👧")].length);

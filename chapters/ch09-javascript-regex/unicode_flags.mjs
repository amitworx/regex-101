// Without u, an emoji is two "characters" (UTF-16 code units).
console.log("😀".length, /^.$/.test("😀"), /^.$/u.test("😀"));

// u and v enable \p{...} Unicode properties.
console.log("Ünïcödé abc".match(/\p{Letter}+/gu));

// v adds set operations inside classes: letters minus ASCII letters.
console.log("Ünïcödé abc".match(/[\p{Letter}--[a-zA-Z]]/gv));

const text = "Line one\nline TWO";

console.log(text.match(/^line/gim));          // i: ignore case, m: ^ per line
console.log(/one.line/.test(text), /one.line/s.test(text));  // s: dot matches newline

// y (sticky): match only exactly at lastIndex.
const sticky = /\d+/y;
sticky.lastIndex = 3;
console.log(sticky.exec("ab 42 7")?.[0], sticky.exec("ab 42 7"));

// d: report the start and end index of every group.
const m = /(?<num>\d+)/d.exec("ab 42");
console.log(m.indices.groups.num);

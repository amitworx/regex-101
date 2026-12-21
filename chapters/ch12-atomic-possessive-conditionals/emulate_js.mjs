// JavaScript has no atomic groups or possessive quantifiers (as of ES2025).
// Emulate (?>X) with (?=(X))\1: the lookahead matches X once, and the
// backreference consumes exactly that text, with nothing to backtrack into.
const atomic = /\b(?=(int|integer))\1\b/g;
console.log("integer int interval".match(atomic));

// Possessive \d++ becomes (?=(\d+))\1
console.log(/^(?=(\d+))\1!$/.test("123!"), /^(?=(\d+))\1!$/.test("123?"));

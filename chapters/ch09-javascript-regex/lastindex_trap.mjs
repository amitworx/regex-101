const hasDigit = /\d/g;   // g makes the regex remember where it stopped

for (const s of ["a1", "b2", "c3", "d4"]) {
  console.log(s, hasDigit.test(s), "lastIndex now", hasDigit.lastIndex);
}

// The fix: don't use g (or y) with test() unless you mean to.
const safe = /\d/;
console.log(["a1", "b2", "c3", "d4"].map((s) => safe.test(s)));

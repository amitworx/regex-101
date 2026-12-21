// A literal: fixed patterns you know while writing the code.
const year = /\b\d{4}\b/g;

// The constructor: patterns built at run time from strings.
const word = "cat";
const wholeWord = new RegExp(`\\b${RegExp.escape(word)}\\b`, "gi");

console.log("In 1999 and 2026".match(year));
console.log("Cat, catalog, CAT".match(wholeWord));
console.log(wholeWord.source, wholeWord.flags);

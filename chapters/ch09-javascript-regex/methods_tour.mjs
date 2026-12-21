const text = "Ada 36, Alan 41, Grace 85";

console.log(/\d+/.test(text));                 // RegExp.test   -> boolean
console.log(text.search(/\d+/));               // String.search -> index or -1
console.log(text.match(/\d+/)[0]);             // match without g -> first match + groups
console.log(text.match(/\d+/g));               // match with g -> all matches, no groups
console.log([...text.matchAll(/(\w+) (\d+)/g)].map((m) => m[1]));  // all matches WITH groups
console.log(text.split(/,\s*/));               // String.split

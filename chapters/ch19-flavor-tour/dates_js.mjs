const text = "Start 2026-12-21, end 2027-01-05.";
const date = /(?<y>\d{4})-(?<m>\d{2})-(?<d>\d{2})/g;   // a literal: no doubling

console.log(text.match(/(?<y>\d{4})-(?<m>\d{2})-(?<d>\d{2})/).groups.y);  // first match
console.log(text.match(date).join(", "));                                 // every match (g)
console.log(text.replace(date, "$<d>/$<m>/$<y>"));                       // $<name> in replacements

console.log(/^\d{4}$/.test("2026\n") ? "valid" : "invalid");  // $ means the very end in JS

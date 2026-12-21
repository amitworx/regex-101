const text = "Released on 2026-12-21 in London.";

const m = text.match(/(?<year>\d{4})-(?<month>\d{2})-(?<day>\d{2})/);
console.log(m[0], m[1], m.groups.day);

// Backreferences: \1 by number, \k<name> by name.
console.log("is is a test test".match(/\b(?<w>\w+) \k<w>\b/g));

// In replacements: $1 by number, $<name> by name.
console.log(text.replace(/(?<y>\d{4})-(?<m>\d{2})-(?<d>\d{2})/, "$<d>/$<m>/$<y>"));

// matchAll gives every match WITH its groups.
for (const g of "Ada: 36, Alan: 41".matchAll(/(\w+): (\d+)/g)) {
  console.log(g[1], "->", Number(g[2]));
}

// Flags go after the closing slash.
console.log("Hello\nhello".match(/^hello/gim));

// Modifiers: scoped flags inside the pattern (ES2025, Node 23+).
console.log("HELLO World, hello world".match(/(?i:hello) World/g));

// JavaScript has no verbose flag. Build long patterns from parts instead.
const area = String.raw`\(?(?<area>\d{3})\)?`;
const sep = String.raw`[-. ]?`;
const phone = new RegExp(String.raw`^${area}${sep}(?<ex>\d{3})${sep}(?<line>\d{4})$`);
console.log("(555) 867 5309".match(phone).groups);

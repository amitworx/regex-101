const text = "Tea 2.50, cake 3.75";

// Without g, replace changes only the first match.
console.log(text.replace(/\d+\.\d{2}/, "?"));
console.log(text.replace(/\d+\.\d{2}/g, "?"));

// replaceAll insists on the g flag (it throws without it).
console.log(text.replaceAll(/\d/g, "#"));

// Special patterns: $& whole match, $1 group, $$ a literal dollar sign.
console.log(text.replace(/\d+\.\d{2}/g, "$$$&"));

// A function gets the match, then each group, then more details.
console.log(text.replace(/(\w+) (\d+\.\d{2})/g, (all, item, price) =>
  `${item.toUpperCase()}=${(price * 1.2).toFixed(2)}`));

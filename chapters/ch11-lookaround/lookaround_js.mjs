const text = "$5 USD 7 EUR 9";

// JavaScript lookbehind may have ANY width, even unbounded.
console.log(text.match(/(?<=\$|USD )\d+/g));
console.log("price: 42, qty: 3".match(/(?<=\w+: )\d+/g));

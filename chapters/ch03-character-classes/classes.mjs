const text = "Prices: 42, ٤٢ (Arabic-Indic)";

// In JavaScript, \d is always just [0-9], even with Unicode text.
console.log(text.match(/\d+/g));

// Classes, ranges and negation work the same as in Python.
console.log("grey, gray, groy".match(/gr[ae]y/g));
console.log("hello world".match(/[^aeiou ]/g).join(""));

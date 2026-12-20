const text = "Pi is 3.14, not 3514.";

// In a regex literal, escape the dot with one backslash.
console.log(text.match(/3\.14/g));

// In the RegExp constructor the pattern is a string,
// so the backslash itself must be escaped: "\\."
console.log(text.match(new RegExp("3\\.14", "g")));

// RegExp.escape (Node 24+) makes user input safe, like Python's re.escape.
const userInput = "C++ (2nd ed.)";
const safe = new RegExp(RegExp.escape(userInput));
console.log(safe.test("I am reading C++ (2nd ed.) today"));

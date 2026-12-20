const text = "The cat sat on the mat.";

// A regex literal lives between two slashes.
const match = text.match(/cat/);
console.log(match[0], "at index", match.index);

// The g flag means "global": find every match, not just the first.
console.log(text.match(/.at/g));

// test() just answers yes or no.
console.log(/dog/.test(text));

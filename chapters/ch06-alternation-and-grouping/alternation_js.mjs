const text = "I write JavaScript and Java.";

console.log(text.match(/Java|JavaScript/g));
console.log(text.match(/\b(?:Java|JavaScript)\b/g));

// match() with g ignores groups; it always returns whole matches.
console.log("report.pdf photo.jpg".match(/\w+\.(pdf|jpg)/g));

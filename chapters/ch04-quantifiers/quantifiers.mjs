const html = "<b>bold</b> and <i>italic</i>";

console.log(html.match(/<.+>/g));
console.log(html.match(/<.+?>/g));
console.log("7 42 123 2024".match(/\d{2,3}/g));

// JavaScript has no {,n} form: without the u flag it is read as literal text.
console.log(/a{,2}/.test("a{,2}"));

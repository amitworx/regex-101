// Chapter 9 exercise solutions. Run: node exercises.mjs
import assert from "node:assert/strict";

// 1. All numbers, as numbers.
assert.deepEqual("3 cats, 10 dogs".match(/\d+/g).map(Number), [3, 10]);

// 2. Named groups with matchAll into objects.
const people = [..."Ada:36 Alan:41".matchAll(/(?<name>\w+):(?<age>\d+)/g)].map((m) => ({ ...m.groups }));
assert.deepEqual(people, [{ name: "Ada", age: "36" }, { name: "Alan", age: "41" }]);

// 3. Fix the lastIndex bug.
const isCode = /^[A-Z]{3}\d{3}$/;
assert.deepEqual(["ABC123", "XYZ789"].map((s) => isCode.test(s)), [true, true]);

// 4. Swap first and last names with $<name>.
assert.equal("Lovelace, Ada".replace(/(?<last>\w+), (?<first>\w+)/, "$<first> $<last>"), "Ada Lovelace");

// 5. Build a whole-word regex from user input.
const term = "C++";
const re = new RegExp(`(?<!\\w)${RegExp.escape(term)}(?!\\w)`, "g");
assert.deepEqual("C++ and C++11".match(re), ["C++"]);

// 6. Count emoji-safe characters.
assert.equal("hi😀".match(/./gu).length, 3);

console.log("All checks passed.");

const log = "INFO  started\nERROR disk full\nINFO  retrying\nERROR gave up";

// The m flag makes ^ and $ work per line, like Python's re.MULTILINE.
console.log(log.match(/^ERROR.*/gm));

// \b works the same way...
console.log("cat catalog bobcat".match(/\bcat\b/g));

// ...but JavaScript's \b only knows ASCII word characters, even with the u flag.
console.log("café".match(/\bcaf\b/u));

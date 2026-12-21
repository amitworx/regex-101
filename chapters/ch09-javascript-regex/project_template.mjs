// A tiny template engine: {{ name }} is replaced from a data object.
function render(template, data) {
  return template.replace(/\{\{\s*(?<key>[\w.]+)\s*\}\}/g, (match, key) => {
    const value = key.split(".").reduce((obj, part) => obj?.[part], data);
    return value === undefined ? match : String(value);
  });
}

const data = { user: { name: "Ada", city: "London" }, count: 3 };

console.log(render("Hello {{user.name}} from {{ user.city }}!", data));
console.log(render("You have {{count}} new messages.", data));
console.log(render("Unknown keys stay: {{missing}}", data));

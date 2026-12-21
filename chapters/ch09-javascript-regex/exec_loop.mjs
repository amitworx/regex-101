const re = /(?<key>\w+)=(?<value>\w+)/g;
const text = "a=1 b=2 c=3";

// The classic exec loop, before matchAll existed.
let m;
while ((m = re.exec(text)) !== null) {
  console.log(m.groups.key, m.groups.value, "next search starts at", re.lastIndex);
}

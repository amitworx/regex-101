import re

# Build big patterns from small, named, tested parts.
OCTET = r"(?:25[0-5]|2[0-4]\d|1\d\d|[1-9]?\d)"
IPV4 = rf"{OCTET}(?:\.{OCTET}){{3}}"   # {{3}} is a literal {3} inside an f-string

ip = re.compile(rf"\b{IPV4}\b")
print(ip.findall("hosts 10.0.0.1, 192.168.1.254 and 999.1.1.1"))

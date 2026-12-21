import ipaddress
from urllib.parse import urlsplit

# IP addresses: the ipaddress module knows every rule, including IPv6.
for s in ["192.168.0.1", "256.1.1.1", "::1", "2001:db8::42"]:
    try:
        print(f"{s:13} -> IPv{ipaddress.ip_address(s).version}")
    except ValueError:
        print(f"{s:13} -> invalid")

# URLs: let urllib split them, then check the parts you care about.
for s in ["https://example.com/a?b=1", "ftp://files.example.org", "example.com", "https://"]:
    parts = urlsplit(s)
    ok = parts.scheme in {"http", "https"} and bool(parts.netloc)
    print(f"{s:26} -> {ok}")

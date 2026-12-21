from log_pattern import LINE

line = ('198.51.100.23 - ada [21/Dec/2026:09:16:40 +0000] "POST /login HTTP/1.1" '
        '302 0 "-" "curl/8.9.1" 0.150')

m = LINE.match(line)
for key, value in m.groupdict().items():
    print(f"{key:9} {value}")

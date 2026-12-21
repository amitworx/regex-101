package main

import (
	"fmt"
	"regexp"
)

func main() {
	text := "Start 2026-12-21, end 2027-01-05."
	// Backquoted raw strings keep backslashes. RE2 syntax: (?P<name>...) or (?<name>...).
	re := regexp.MustCompile(`(?P<y>\d{4})-(?P<m>\d{2})-(?P<d>\d{2})`)

	m := re.FindStringSubmatch(text) // first match with groups
	fmt.Println(m[re.SubexpIndex("y")])

	fmt.Println(re.FindAllString(text, -1))             // every match; -1 = no limit
	fmt.Println(re.ReplaceAllString(text, "${d}/${m}/${y}"))

	fmt.Println(regexp.MustCompile(`^\d{4}$`).MatchString("2026"))
	// No lookaround or backreferences: this would panic at MustCompile.
	// regexp.MustCompile(`(?<=\$)\d+`)
}

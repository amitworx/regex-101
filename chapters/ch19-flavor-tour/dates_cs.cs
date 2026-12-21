using System.Text.RegularExpressions;

var text = "Start 2026-12-21, end 2027-01-05.";
var re = new Regex(@"(?<y>\d{4})-(?<m>\d{2})-(?<d>\d{2})");   // verbatim string: no doubling

Console.WriteLine(re.Match(text).Groups["y"].Value);           // first match
Console.WriteLine(string.Join(", ", re.Matches(text).Select(m => m.Value)));
Console.WriteLine(re.Replace(text, "${d}/${m}/${y}"));          // ${name} in replacements

Console.WriteLine(Regex.IsMatch("2026\n", @"^\d{4}\z") ? "valid" : "invalid");

// .NET extras: a timeout, and a linear-time engine option.
var safe = new Regex(@"^(\w+)+!$", RegexOptions.NonBacktracking);
Console.WriteLine(safe.IsMatch(new string('a', 50_000) + "?"));

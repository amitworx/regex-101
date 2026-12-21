use regex::Regex;

fn main() {
    let text = "Start 2026-12-21, end 2027-01-05.";
    // r"..." raw strings keep backslashes. Rust's regex is linear-time, like RE2.
    let re = Regex::new(r"(?<y>\d{4})-(?<m>\d{2})-(?<d>\d{2})").unwrap();

    let caps = re.captures(text).unwrap(); // first match with groups
    println!("{}", &caps["y"]);

    let all: Vec<&str> = re.find_iter(text).map(|m| m.as_str()).collect();
    println!("{:?}", all);

    println!("{}", re.replace_all(text, "$d/$m/$y"));

    println!("{}", Regex::new(r"^\d{4}$").unwrap().is_match("2026"));
    // Lookaround is a compile error at run time:
    println!("{}", Regex::new(r"(?<=\$)\d+").is_err());
}

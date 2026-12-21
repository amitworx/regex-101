import java.util.regex.Matcher;
import java.util.regex.Pattern;

public class Dates {
    public static void main(String[] args) {
        String text = "Start 2026-12-21, end 2027-01-05.";
        // Java strings need doubled backslashes (or a text block).
        Pattern re = Pattern.compile("(?<y>\\d{4})-(?<m>\\d{2})-(?<d>\\d{2})");

        Matcher m = re.matcher(text);
        if (m.find()) System.out.println(m.group("y"));        // first match

        System.out.println(re.matcher(text).results()          // every match (Java 9+)
                .map(r -> r.group()).toList());

        System.out.println(re.matcher(text).replaceAll("${d}/${m}/${y}"));

        System.out.println("2026".matches("\\d{4}"));          // matches() = whole string
    }
}

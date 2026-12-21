<?php
$text = "Start 2026-12-21, end 2027-01-05.";
$re = '/(?<y>\d{4})-(?<m>\d{2})-(?<d>\d{2})/';   // PCRE patterns need delimiters

preg_match($re, $text, $m);                       // first match
echo $m['y'], "\n";

preg_match_all($re, $text, $all);                 // every match
echo implode(", ", $all[0]), "\n";

echo preg_replace($re, '$3/$2/$1', $text), "\n";   // replace every match

echo preg_match('/^\d{4}$/D', "2026\n") ? "valid" : "invalid", "\n";  // D: $ = very end

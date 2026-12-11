<?php
declare(strict_types=1);
// Reference only; requires 64-bit PHP.
if (PHP_INT_SIZE !== 8) { throw new RuntimeException('64-bit PHP required'); }
function frame(string $s): string {
    if (!preg_match('/\A[a-z0-9._:-]{1,256}\z/D', $s)) { throw new RuntimeException('invalid field'); }
    return pack('N', strlen($s)) . $s;
}
function word(string $seed, string $scope, int $counter): int {
    if ($counter < 0) { throw new RuntimeException('counter'); }
    $hash = hash_hmac('sha256', "void-game-draw-v1\0" . frame($scope) . pack('N2', $counter >> 32, $counter & 0xffffffff), $seed, true);
    $parts = unpack('Nhi/Nlo', substr($hash, 0, 8));
    return (($parts['hi'] & 0x7fffffff) << 32) | $parts['lo'];
}
function uniform(string $seed, string $scope, int $bound, int &$counter): int {
    if ($bound <= 0) { throw new RuntimeException('bound'); }
    $threshold = ((PHP_INT_MAX % $bound) + 1) % $bound;
    do {
        if ($counter === PHP_INT_MAX) { throw new RuntimeException('counter exhausted'); }
        $x = word($seed, $scope, $counter++);
    } while ($x < $threshold);
    return $x % $bound;
}
function requireSame(mixed $a, mixed $b): void {
    if ($a !== $b) { throw new RuntimeException('vector mismatch'); }
}
$v = json_decode(file_get_contents(__DIR__ . '/results.json'), true, 512, JSON_THROW_ON_ERROR);
$seed = hash_hmac('sha256', "void-game-seed-v1\0" . implode('', array_map('frame', $v['identity'])), hex2bin($v['fixture_key_hex']), true);
requireSame(bin2hex($seed), $v['seed_hex']);
$draws = 0; $words = 0;
foreach ($v['vectors'] as $row) {
    $counter = 0;
    foreach ($row['first_words'] as $i => $expected) { requireSame((string)word($seed,$row['scope'],$i),$expected); $words++; }
    foreach ($row['draws'] as $draw) {
        requireSame($counter,$draw['counter_before']);
        requireSame((string)uniform($seed,$row['scope'],(int)$row['bound'],$counter),$draw['value']);
        requireSame($counter,$draw['counter_after']); $draws++;
    }
}
echo "OK: $draws draws, $words words, seed and counters verified\n";

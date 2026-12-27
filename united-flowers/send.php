<?php
/* Emails the contact and careers forms to the company.
   Needs a host with PHP 7.4 or newer and working mail(), which the WordPress host already has. */
declare(strict_types=1);

const TO = 'info@unitedflowers.biz';
const FROM = 'website@unitedflowers.biz'; // keep this on the site's own domain, or messages may land in spam
const MAX_CV = 5 * 1024 * 1024;
const PER_HOUR = 10; // messages accepted from one address in an hour

$SAY = [
    'sent' => ['Thank you. Your message has been sent.', 'شكرًا لك. تم إرسال رسالتك.'],
    'fields' => ['Please fill in your name, phone, email and message.', 'يرجى تعبئة الاسم والهاتف والبريد الإلكتروني والرسالة.'],
    'email' => ['Please check the email address.', 'يرجى التحقق من البريد الإلكتروني.'],
    'cv' => ['Please attach your CV as one PDF, Word or JPEG file, up to 5 MB.', 'يرجى إرفاق سيرتك الذاتية في ملف واحد بصيغة PDF أو Word أو JPEG، بحد أقصى 5 ميجابايت.'],
    'busy' => ['Too many messages from this connection. Please try again in an hour.', 'عدد كبير من الرسائل من هذا الاتصال. يرجى المحاولة بعد ساعة.'],
    'failed' => ['The message could not be sent. Please email ' . TO . '.', 'تعذّر إرسال الرسالة. يرجى مراسلتنا على ' . TO . '.'],
];

$ar = ($_POST['lang'] ?? '') === 'ar';

function finish(int $code, string $key): void
{
    global $SAY, $ar;
    $text = $SAY[$key][$ar ? 1 : 0];
    http_response_code($code);
    header('Cache-Control: no-store');
    header('X-Content-Type-Options: nosniff');
    if (strpos($_SERVER['HTTP_ACCEPT'] ?? '', 'application/json') !== false) {
        header('Content-Type: application/json; charset=utf-8');
        echo json_encode(['ok' => $code === 200, 'failed' => $key === 'failed', 'message' => $text], JSON_UNESCAPED_UNICODE);
        exit;
    }
    // browsers without JavaScript get a small page
    header('Content-Type: text/html; charset=utf-8');
    $home = $ar ? 'ar/' : './';
    echo '<!doctype html><html lang="' . ($ar ? 'ar" dir="rtl' : 'en') . '"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>United Flowers</title><link rel="stylesheet" href="assets/site.css"><body class="sunny"><main class="wrap head"><h1 style="font-size:clamp(30px,5vw,56px)">'
        . htmlspecialchars($text) . '</h1><p style="margin-top:28px"><a class="btn" href="' . $home . '">' . ($ar ? 'الصفحة الرئيسية' : 'Home page') . '</a></p></main></body></html>';
    exit;
}

if (($_SERVER['REQUEST_METHOD'] ?? '') !== 'POST') {
    header('Allow: POST');
    finish(405, 'failed');
}
// a request larger than the server accepts arrives with no fields at all
if (!$_POST && (int) ($_SERVER['CONTENT_LENGTH'] ?? 0) > 0) {
    finish(413, 'cv');
}
$origin = (string) parse_url($_SERVER['HTTP_ORIGIN'] ?? '', PHP_URL_HOST);
if ($origin !== '' && strcasecmp($origin, (string) preg_replace('/:\d+$/', '', $_SERVER['HTTP_HOST'] ?? '')) !== 0) {
    finish(403, 'failed');
}
// people never see this field; form-filling robots do
if (($_POST['website'] ?? '') !== '') {
    finish(200, 'sent');
}

$line = static function (string $name, int $max): string {
    $v = $_POST[$name] ?? '';
    $v = is_string($v) ? trim((string) preg_replace('/[\x00-\x1F\x7F]+/', ' ', $v)) : '';
    return preg_match('/^.{0,' . $max . '}/us', $v, $m) ? $m[0] : '';
};
$name = $line('your-name', 100);
$phone = $line('your-phone', 40);
$email = $line('your-email', 120);
$text = $_POST['your-message'] ?? '';
$text = is_string($text) ? trim(str_replace("\r\n", "\n", substr($text, 0, 20000))) : '';
if ($name === '' || $phone === '' || $email === '' || $text === '') {
    finish(422, 'fields');
}
if (!filter_var($email, FILTER_VALIDATE_EMAIL)) {
    finish(422, 'email');
}

$careers = ($_POST['form'] ?? '') === 'careers';
$cv = null;
if ($careers) {
    $f = $_FILES['cv'] ?? null;
    if (!is_array($f) || is_array($f['error'] ?? null) || $f['error'] !== UPLOAD_ERR_OK || $f['size'] < 1 || $f['size'] > MAX_CV || !is_uploaded_file($f['tmp_name'])) {
        finish(422, 'cv');
    }
    $data = (string) file_get_contents($f['tmp_name']);
    $ext = strtolower(pathinfo((string) $f['name'], PATHINFO_EXTENSION));
    // extension => [what the file must start with, its type]
    $kinds = [
        'pdf' => ['%PDF', 'application/pdf'],
        'doc' => ["\xD0\xCF\x11\xE0", 'application/msword'],
        'docx' => ["PK\x03\x04", 'application/vnd.openxmlformats-officedocument.wordprocessingml.document'],
        'jpg' => ["\xFF\xD8\xFF", 'image/jpeg'],
        'jpeg' => ["\xFF\xD8\xFF", 'image/jpeg'],
    ];
    if (!isset($kinds[$ext]) || strncmp($data, $kinds[$ext][0], strlen($kinds[$ext][0])) !== 0) {
        finish(422, 'cv');
    }
    $cv = ['data' => $data, 'type' => $kinds[$ext][1], 'name' => 'CV.' . $ext];
}

$log = sys_get_temp_dir() . '/uf-form-' . hash('sha256', ($_SERVER['REMOTE_ADDR'] ?? '') . __FILE__);
if ($h = @fopen($log, 'c+')) {
    flock($h, LOCK_EX);
    $recent = array_filter(array_map('intval', explode("\n", (string) stream_get_contents($h))), static function (int $t): bool {
        return $t > time() - 3600;
    });
    if (count($recent) >= PER_HOUR) {
        fclose($h);
        finish(429, 'busy');
    }
    $recent[] = time();
    ftruncate($h, 0);
    rewind($h);
    fwrite($h, implode("\n", $recent));
    fclose($h);
}

// headers may only hold plain characters, so Arabic is encoded, in pieces that never split a letter
$encode = static function (string $s): string {
    if (!preg_match('/[^\x20-\x7E]/', $s)) {
        return $s;
    }
    $out = [];
    $part = '';
    foreach (preg_split('//u', $s, -1, PREG_SPLIT_NO_EMPTY) ?: [] as $c) {
        if (strlen($part . $c) > 42) {
            $out[] = $part;
            $part = '';
        }
        $part .= $c;
    }
    $out[] = $part;
    return implode("\r\n ", array_map(static function (string $p): string {
        return '=?UTF-8?B?' . base64_encode($p) . '?=';
    }, $out));
};

$subject = ($careers ? 'Career enquiry: ' : 'Website enquiry: ') . $name;
$body = $text . "\n\nName: $name\nPhone: $phone\nEmail: $email\nPage language: " . ($ar ? 'Arabic' : 'English') . "\n";
$plain = "Content-Type: text/plain; charset=UTF-8\r\nContent-Transfer-Encoding: base64";
$coded = chunk_split(base64_encode($body));
$headers = 'From: United Flowers website <' . FROM . ">\r\nReply-To: <$email>\r\nMIME-Version: 1.0\r\n";
if ($cv) {
    $b = 'uf' . bin2hex(random_bytes(12));
    $headers .= "Content-Type: multipart/mixed; boundary=\"$b\"";
    $coded = "--$b\r\n$plain\r\n\r\n$coded\r\n--$b\r\nContent-Type: {$cv['type']}; name=\"{$cv['name']}\"\r\nContent-Transfer-Encoding: base64\r\nContent-Disposition: attachment; filename=\"{$cv['name']}\"\r\n\r\n" . chunk_split(base64_encode($cv['data'])) . "--$b--\r\n";
} else {
    $headers .= $plain;
}
$sent = @mail(TO, $encode($subject), $coded, $headers, '-f' . FROM);
finish($sent ? 200 : 502, $sent ? 'sent' : 'failed');

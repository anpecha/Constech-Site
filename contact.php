<?php
declare(strict_types=1);
if ($_SERVER['REQUEST_METHOD'] !== 'POST') { http_response_code(405); exit('Método não permitido.'); }
// TODO André: confirmar se este é o e-mail comercial correto.
$address = 'comercial@constechtecnologia.com';
$firstName = trim((string)($_POST['first_name'] ?? ''));
$lastName = trim((string)($_POST['last_name'] ?? ''));
$email = trim((string)($_POST['email'] ?? ''));
$phone = trim((string)($_POST['phone'] ?? ''));
$comments = trim((string)($_POST['comments'] ?? ''));
function fail(string $m): void { echo '<div class="error_message">'.htmlspecialchars($m, ENT_QUOTES, 'UTF-8').'</div>'; exit; }
if ($firstName === '') fail('Atenção! Você deve digitar seu nome.');
if (!filter_var($email, FILTER_VALIDATE_EMAIL)) fail('Atenção! Por favor insira um endereço de e-mail válido.');
if ($comments === '') fail('Atenção! Por favor escreva sua mensagem.');
$safeName = preg_replace('/[\r\n]+/', ' ', trim($firstName.' '.$lastName));
$safeEmail = preg_replace('/[\r\n]+/', '', $email);
$subject = 'Contato pelo site Constech: '.$safeName;
$body = "Nome: {$safeName}\nE-mail: {$safeEmail}\nTelefone: {$phone}\n\nMensagem:\n{$comments}\n";
$headers = ['From: site@constechtecnologia.com','Reply-To: '.$safeEmail,'MIME-Version: 1.0','Content-type: text/plain; charset=UTF-8'];
if (mail($address, $subject, $body, implode("\r\n", $headers))) {
    echo '<fieldset><div id="success_page"><h1>E-mail enviado com sucesso.</h1><p>Obrigado, '.htmlspecialchars($firstName, ENT_QUOTES, 'UTF-8').'. Sua mensagem foi enviada para nós, logo entraremos em contato.</p></div></fieldset>';
} else { http_response_code(500); echo 'Não foi possível enviar agora. Tente novamente ou fale conosco pelo telefone.'; }

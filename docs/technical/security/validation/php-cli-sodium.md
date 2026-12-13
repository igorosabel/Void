# Comprobación de capacidades PHP CLI — 13 de diciembre de 2026

Evidencia aportada por el usuario en T11.9, ejecutada en su servidor con `/opt/plesk/php/8.6/bin/php`. No se han ejecutado estas pruebas desde ChatGPT ni en PHP-FPM.

```text
PHP: 8.6.0
Sodium: OK
Libsodium: 1.0.18
XChaCha20-Poly1305: OK
Architecture: 64 bits
SortDirection: OK
```

La comprobación utilizó `extension_loaded('sodium')`, `SODIUM_LIBRARY_VERSION`, `function_exists('sodium_crypto_aead_xchacha20poly1305_ietf_encrypt')`, `PHP_INT_SIZE * 8` y `enum_exists('SortDirection')`. Confirma presencia, no prueba de round-trip, autenticidad de ciphertext, rendimiento ni compatibilidad FPM. [Manual SortDirection](https://www.php.net/manual/es/enum.sortdirection.php): casos Ascending/Descending. La evidencia anterior [Argon2id CLI](php-cli-argon2id.md) se conserva intacta (72,53 ms hash, 66,63 ms verify, 64MiB/3/1, intl/mbstring/pcre e ICU76.1). T13/T14 comprobar ambiente real CLI/FPM, vectores y round-trip, recuperación, carga, extensiones y permisos. Sin secretos reales.

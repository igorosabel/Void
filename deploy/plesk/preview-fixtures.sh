#!/bin/sh
# Synthetic fixture only. Run as the Plesk subscription user, never root.
set -eu
umask 022
[ "$(id -un)" = osumi ] || { echo "Run as osumi"; exit 1; }
root=/var/www/vhosts/osumi.es/void.osumi.es
public="$root/public"
backup="$root/synthetic-a08c-verified"
[ -d "$public" ] && [ ! -L "$public" ] || { echo "Invalid public directory"; exit 1; }
cd "$public"
[ "$(pwd -P)" = "$public" ] || { echo "Unexpected resolved path"; exit 1; }

inventory() {
    find . -mindepth 1 -print | LC_ALL=C sort
}
expected_inventory() {
    cat <<'INVENTORY'
./app-shell.html
./assets
./assets/fonts
./assets/fonts/inter
./assets/fonts/inter/LICENSE
./assets/fonts/inter/gzip-probe.woff2
./assets/fonts/inter/test.woff2
./assets/gzip-probe.webp
./assets/test.webp
./favicon.ico
./gzip-probe.css
./gzip-probe.js
./i18n
./i18n/es
./i18n/es/gzip-probe.json
./i18n/es/public.json
./index.html
./legal
./legal/manifest.json
./main-TEST1234.js
./robots.txt
./sitemap.xml
./styles-TEST1234.css
INVENTORY
}

verify() {
    [ "$(inventory)" = "$(expected_inventory)" ] || {
        echo "Unexpected fixture inventory; nothing moved"
        exit 1
    }
    [ -z "$(find . ! -type d ! -type f -print)" ] || {
        echo "Non-regular fixture entry; nothing moved"
        exit 1
    }
    sha256sum -c <<'CHECKSUMS'
dc47dcafe256afdbfa466e76caa57473aefa36bf300c290cd96b06baa3f28513  ./app-shell.html
1f83d8864971835b51d8c32d17ea6c9afb14a59f326b39915b34ba63750ad953  ./assets/fonts/inter/LICENSE
dd4e6730520932767ec0a9e33fe19c4ce24399d6eba4ff62f13013c9ed30ef87  ./assets/fonts/inter/gzip-probe.woff2
8ffac2ad17aff23929e384f61abdd37aa31198fdfdb992ee3be087530681865e  ./assets/fonts/inter/test.woff2
dd4e6730520932767ec0a9e33fe19c4ce24399d6eba4ff62f13013c9ed30ef87  ./assets/gzip-probe.webp
eba70d8202d9aa491164e0ad08f20f891ff264cb3e53b09feb12161d1f98d5bf  ./assets/test.webp
9d20f78ee761ad295f80f14a6a637a513ef2f42304b6dc1470bdf073f507266a  ./favicon.ico
2f1ff185af4d5a6271039066d3ec2303234267e66bf867cca2d2d4fd3e5e3dab  ./gzip-probe.css
7b90330fb6af40df0ab5dde2eca957cad17284e1e6df873da97af62aa11724db  ./gzip-probe.js
ab4951efb199047f14a5c6f11e93148ab1e546d00a7d3a0f7be96cf166addc49  ./i18n/es/gzip-probe.json
55561c999d6bbe58844f70c96f2e3de48f315dfb6502abd12177dbe20762423e  ./i18n/es/public.json
dd50e02271cc3a46b539722f34d09aece2298fee21e98c2c333efccad6b9a391  ./index.html
55561c999d6bbe58844f70c96f2e3de48f315dfb6502abd12177dbe20762423e  ./legal/manifest.json
b5f17e4983ce223deb40fbd674c1bf78f79121ecf61933786448b71daad9ee59  ./main-TEST1234.js
331ea9090db0c9f6f597bd9840fd5b171830f6e0b3ba1cb24dfa91f0c95aedc1  ./robots.txt
4e8404f32119735a33ecfd1f5a6f64f74d885ff05be9b03329b1b9d74982c47f  ./sitemap.xml
8630ab17a7a8a8ffb040773a5502e99e3bfd5a0c5287255b0a4d529945c3ebd8  ./styles-TEST1234.css
CHECKSUMS
}

case "${1:-}" in
    verify)
        verify
        ;;
    create)
        [ -z "$(inventory)" ] || { echo "Public directory must be empty"; exit 1; }
        set -C
        mkdir -p assets
        mkdir -p assets/fonts
        mkdir -p assets/fonts/inter
        mkdir -p i18n
        mkdir -p i18n/es
        mkdir -p legal
        printf '%s' 'PCFkb2N0eXBlIGh0bWw+PGh0bWw+PGJvZHk+Vk9JRF9URVNUX1NIRUxMPC9ib2R5PjwvaHRtbD4K' | base64 -d > app-shell.html
        printf '%s' 'Vk9JRF9URVNUX0xJQ0VOU0UK' | base64 -d > assets/fonts/inter/LICENSE
        awk 'BEGIN { for (i=0;i<8192;i++) printf "a" }' > assets/fonts/inter/gzip-probe.woff2
        printf '%s' 'Vk9JRF9URVNUX0ZPTlQK' | base64 -d > assets/fonts/inter/test.woff2
        awk 'BEGIN { for (i=0;i<8192;i++) printf "a" }' > assets/gzip-probe.webp
        printf '%s' 'Vk9JRF9URVNUX1dFQlAK' | base64 -d > assets/test.webp
        printf '%s' 'Vk9JRF9URVNUX0lDTwo=' | base64 -d > favicon.ico
        awk 'BEGIN { for (i=0;i<256;i++) print ".compression-test { color: white; }" }' > gzip-probe.css
        awk 'BEGIN { for (i=0;i<256;i++) print "console.log(\"Void compression test\");" }' > gzip-probe.js
        awk 'BEGIN { printf "{\"payload\":\""; for (i=0;i<8192;i++) printf "a"; print "\"}" }' > i18n/es/gzip-probe.json
        printf '%s' 'eyJ0ZXN0IjogdHJ1ZX0K' | base64 -d > i18n/es/public.json
        printf '%s' 'PCFkb2N0eXBlIGh0bWw+PGh0bWw+PGJvZHk+Vk9JRF9URVNUX0xBTkRJTkc8L2JvZHk+PC9odG1sPgo=' | base64 -d > index.html
        printf '%s' 'eyJ0ZXN0IjogdHJ1ZX0K' | base64 -d > legal/manifest.json
        printf '%s' 'Y29uc29sZS5sb2coIlZPSURfVEVTVF9KUyIpOwo=' | base64 -d > main-TEST1234.js
        printf '%s' 'VXNlci1hZ2VudDogKgpEaXNhbGxvdzogLwo=' | base64 -d > robots.txt
        printf '%s' 'PD94bWwgdmVyc2lvbj0iMS4wIj8+PHVybHNldC8+Cg==' | base64 -d > sitemap.xml
        printf '%s' 'Ym9keSB7IGNvbG9yOiB3aGl0ZTsgfQo=' | base64 -d > styles-TEST1234.css

        verify
        ;;
    retire)
        verify
        [ ! -e "$backup" ] && [ ! -L "$backup" ] || {
            echo "Backup path already exists; nothing moved"
            exit 1
        }
        mkdir -m 700 "$backup"
        for entry in ./*; do
            mv -- "$entry" "$backup/"
        done
        [ -z "$(inventory)" ] || { echo "Public directory not empty"; exit 1; }
        echo "Fixture retired outside public: $backup"
        ;;
    *)
        echo "Usage: sh preview-fixtures.sh create|verify|retire"
        exit 2
        ;;
esac

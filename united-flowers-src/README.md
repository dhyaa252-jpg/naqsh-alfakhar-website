# United Flowers website

The finished site is the `united-flowers/` folder: plain HTML, CSS and JavaScript that any web host can serve, plus one small PHP file that sends the forms.

- `data.mjs`: products, brands, packaging tables and contact details. `say` is the short line on each brand's picture
- `ar.mjs`: the Arabic text, keyed by the English text it replaces. If you change English wording, change its key here too; the build stops and lists anything with no Arabic
- `catalogue.mjs`: the 40-page catalogue in English and Arabic, from the same product data. Run `node catalogue.mjs` (needs Playwright) to rebuild the PDF, then turn its pages into `united-flowers/assets/cat/01.webp` to `40.webp` for the flip book
- `catalogue/`: the pictures the catalogue uses
- `scenes/`: the 3D product sets and plants behind the pictures, with the pack photos in `scenes/packs/`. `scenes.py` explains how to render one
- `scenes/layers.py`, `scenes/liveimg.py`, `scenes/flip.sh`: split each 3D set into backdrop, shadow, packs and flowers, so the products can move under the mouse (`united-flowers/assets/live.js`). Each file starts with how to run it. After changing the catalogue, `bash scenes/flip.sh <layers folder>` rebuilds the PDF, the flip-book pages and the moving files together
- `build.mjs`: page templates. Run `node build.mjs` after any change to rebuild `united-flowers/`
- `united-flowers/assets/`: styles, script, images, videos and the catalogue PDF

Page addresses match the previous WordPress site, so existing links keep working.

Every page is built twice: English at `/page/` and Arabic, right to left, at `/ar/page/`. The button in the header switches between the two.

## Forms

`united-flowers/send.php` emails the contact and careers forms to the address in `TO` at the top of the file. It needs PHP 7.4 or newer with working `mail()`, which the WordPress host has. `FROM` must stay on the site's own domain. The careers form takes one CV (PDF, Word or JPEG, up to 5 MB); if the host allows smaller uploads than that, raise `upload_max_filesize` and `post_max_size` there. Where PHP is not available, the page tells the visitor and offers their own email app with the message filled in.

## Putting it online

1. Back up the current WordPress files and database.
2. Upload the contents of `united-flowers/` to a test folder on the same host and send one message from each form. Check that both arrive, and look in spam.
3. Move the WordPress files out of the web root and upload the contents of `united-flowers/` there, including the hidden `.htaccess` file, which sets caching and the "page not found" page.

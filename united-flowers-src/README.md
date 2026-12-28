# United Flowers website

The finished site is the `united-flowers/` folder: plain HTML, CSS and JavaScript that any web host can serve, plus one small PHP file that sends the forms.

- `data.mjs`: products, brands, packaging tables and contact details. `say` is the short line on each brand's picture
- `ar.mjs`: the Arabic text, keyed by the English text it replaces. If you change English wording, change its key here too; the build stops and lists anything with no Arabic
- `catalogue.mjs`: the 40-page catalogue in English and Arabic, from the same product data (needs Playwright). `bash scenes/flip.sh` runs it; on its own, `node catalogue.mjs` rebuilds only the PDF
- `catalogue/`: the pictures the catalogue uses
- `scenes/`: the small 3D worlds behind the pictures, one per brand (`worlds.py`), the food and props in them (`props.py`), plants, light and camera (`lib.py`), and the real pack photos (`packs/`). Needs Python with Blender's module (`pip install bpy`), Pillow and NumPy. For a quick look at one: `python worlds.py .28 20 4 out/ hanan-oil`
- To change a picture: edit its world in `scenes/worlds.py`; render it with `python scenes/layers.py 1040 18 4 layers/ hanan-oil`; then `bash scenes/flip.sh layers/` updates the catalogue, the PDF, the flip book, the website pictures and the moving parts together. Worlds you did not render keep their pictures. The movement itself is in `united-flowers/assets/live.js`
- `build.mjs`: page templates. Run `node build.mjs` after any change to rebuild `united-flowers/`
- `united-flowers/assets/`: styles, script, images, videos and the catalogue PDF. A video with a lighter `-m.mp4` copy beside it sends that one to phones

## Adding a new kind of product

The menu, home page, products page with its search and filters, footer, sitemap and catalogue all follow two lists in `data.mjs`:

1. `ranges`: add one entry (id, page address, names, a short description). It stays invisible until a brand belongs to it.
2. `brands`: add each brand with `range` set to that id, a background colour `bg`, and `cut`, its pack photo on a transparent background, saved as `united-flowers/assets/img/<name>.webp` (about 900 px tall). Each product in `items` can have its own photo in `pack`.
3. Run `node build.mjs`. It stops and lists every text that still needs Arabic; add those to `ar.mjs` and run it again.
4. For the catalogue, `bash scenes/flip.sh <layers folder>` as below, or with an empty folder if no scene changed. Extra pages and contents entries appear by themselves, with notes pages added to reach a multiple of four.

A pack photo is enough: tiles, product pages and catalogue pages place it on the brand's colour. When a brand gets a 3D scene of its own, name its pictures in `tall`, `img` and `BOOK` in `catalogue.mjs`, like the others.

Colours for light and dark, and the text sizes, are at the top of `united-flowers/assets/site.css` (`:root`, `.night`, `.size0` to `.size3`). Large areas keep only part of a brand's colour at night (`--keep`).

## Building for another address

`SITE=https://other.address/ FORMS=mail node build.mjs` writes that address into the canonical links, sitemap and sharing pictures. `FORMS=mail` is for a host without PHP: the forms open the visitor's email app instead of using `send.php`. Run plain `node build.mjs` afterwards to return to `unitedflowers.biz`, which is what the repository keeps.

Page addresses match the previous WordPress site, so existing links keep working.

Every page is built twice: English at `/page/` and Arabic, right to left, at `/ar/page/`. The button in the header switches between the two.

## Forms

`united-flowers/send.php` emails the contact and careers forms to the address in `TO` at the top of the file. It needs PHP 7.4 or newer with working `mail()`, which the WordPress host has. `FROM` must stay on the site's own domain. The careers form takes one CV (PDF, Word or JPEG, up to 5 MB); if the host allows smaller uploads than that, raise `upload_max_filesize` and `post_max_size` there. Where PHP is not available, the page tells the visitor and offers their own email app with the message filled in.

## Putting it online

1. Back up the current WordPress files and database.
2. Upload the contents of `united-flowers/` to a test folder on the same host and send one message from each form. Check that both arrive, and look in spam.
3. Move the WordPress files out of the web root and upload the contents of `united-flowers/` there, including the hidden `.htaccess` file, which sets caching and the "page not found" page.

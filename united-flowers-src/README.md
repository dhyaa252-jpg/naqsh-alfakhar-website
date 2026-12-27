# United Flowers website

The finished site is the `united-flowers/` folder: plain HTML, CSS and JavaScript that any web host can serve.

- `data.mjs`: products, brands, packaging tables and contact details
- `ar.mjs`: the Arabic text, keyed by the English text it replaces. If you change English wording, change its key here too; the build stops and lists anything with no Arabic
- `build.mjs`: page templates. Run `node build.mjs` after any change to rebuild `united-flowers/`
- `united-flowers/assets/`: styles, script, images, videos and the catalogue PDF

Page addresses match the previous WordPress site, so existing links keep working.

Every page is built twice: English at `/page/` and Arabic, right to left, at `/ar/page/`. The button in the header switches between the two.

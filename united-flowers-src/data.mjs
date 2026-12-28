// All product, brand and company content. Edit here, then run: node build.mjs
// say: the short line shown on the brand's picture, in English and Arabic
// rows: [item code, name, packaging, unit, boxes per pallet, shelf life]; '' = not published
const M18 = '18 months', Y2 = '2 years';
const blend = {
  text: 'A high-quality special blend of vegetable fats with milk fat (AMF). Butter blend gives a creamy, silky mouthfeel and provides the exact result of pure butter. This product range is trans fat free (healthy), with a strong buttery taste and an aroma similar to pure butter.',
  application: 'Suitable for the baking butter confectionery range, cookies and biscuits, muffins, cakes and white bread dough. Can also be used for cooking in place of pure butter.',
  advantages: 'Very cost effective, with excellent baking and cooking performance in the end product.',
  note: 'Butter blend can be produced in various ranges of AMF: 1%, 3%, 5%, 8% and above.',
};
const sfoBlend = 'A perfect and smart blend of healthy oils with sunflower oil. Reasonably high monounsaturated content makes it stable under extreme cooking conditions. This oil ensures the health benefits with great palatability of the food cooked with it. It helps reduce LDL and keeps serum cholesterol under control.';
const cornBlend = 'A blend with all the health benefits of corn oil, which is considered to be the best oil from a health perspective. This blend ensures higher oleic acid, the most beneficial fatty acid, and is highly suitable for all cooking and frying. Health and taste go together with this blend.';
const pastry = {
  title: 'Pastry margarine', tag: 'Trans fat free', img: 'n-unigold-pastry',
  text: 'Prepared from high-quality, specially formulated fats which give very good puff and flakiness. This high-quality margarine provides excellent end-baked puff results, with a perfect layered structure and crispiness. It has good plasticity and does not crack during lamination.',
  application: 'Specially formulated for the preparation of all pastries and confectioneries, pies and sausage.',
  advantages: 'Pastry margarine in blocks is easy to handle, provides good layering effects in the dough and enhanced volume. The final end products have an excellent, pleasant flavour with a buttery aroma and flaky golden colour.',
  rows: [['1021', 'Pastry margarine', '2.5 kg × 10 = 25 kg', 'Box', '', M18]],
};

// Product ranges. A new kind of product needs one entry here, brands with the same `range`, and Arabic in ar.mjs: its page, menu entry, home card,
// filter, footer link, sitemap entry and catalogue section follow by themselves. A range with no brands yet shows nowhere.
// pic: tall picture for the home card; thumb: square picture for the menu (leave either out and the first brand's pack is used)
export const ranges = [
  { id: 'fat', slug: 'fat-range-products', menu: 'Fat range products', title: 'Fat range', short: 'Fats', more: 'More from the fat range', pic: 't-hanan-ghee', thumb: 'n-unigold-sheet',
    lead: 'Margarine, pure butter, butter blends, ghee and shortening, for bakeries, sweet makers and home kitchens.',
    book: { pic: 'fats', ar: 'الدهون', line: ['Every feast has its secret.', 'لكل وليمة سرّها.'] } },
  { id: 'oil', slug: 'oil-range-products', menu: 'Oil range products', title: 'Oil range', short: 'Oils', more: 'More from the oil range', pic: 't-hanan-oil', thumb: 'n-hanan-oil',
    lead: 'Sunflower, corn, canola, soybean, palm olein and olive oils, from 250 ml bottles to 20-litre jerry cans.',
    book: { pic: 'oils', ar: 'الزيوت', line: ['Every meal starts with a drop.', 'كل وجبة تبدأ بقطرة.'] } },
];

export const brands = [
  { slug: 'unigold-croissant-margarine-sheets', say: ['Layers worth the wait.', 'طبقات تستحق الانتظار.'], tall: 't-unigold-sheet', name: 'UniGold', range: 'fat', logo: 'unigold', cut: 'unigold', bg: '#f6d9c4', photo: 'p-croissants',
    line: 'Margarine for crisp, golden layers, and shortening for the fryer.',
    items: [
      { title: 'Croissant margarine sheets', tag: 'Trans fat free', img: 'n-unigold-sheet',
        text: 'Made from the finest types of high-quality fats, specially formulated to give perfect and crisp layers of puff pastry. The 2 kg sheets are very easy to use and are exceptionally pliable, without cracking during the lamination process.',
        application: 'Specifically formulated for the preparation of croissants, high-quality puff pastries and sweets.',
        advantages: 'Easy-to-handle sheets for lamination give the dough a good layering effect and increase its volume. The finished product is excellent, with a pleasant taste, a buttery smell and a golden, flaky appearance.',
        rows: [['1020', 'Croissant margarine sheet', '2 kg × 5 = 10 kg', 'Box', '', M18]] },
      pastry,
      { title: 'Liquid shortening', tag: 'Non-hydrogenated', img: 'n-shortening',
        text: 'Clear, non-hydrogenated liquid shortening for deep frying, with 0 g trans fat.',
        rows: [['1023', 'UniGold liquid shortening', '17 Ltr', 'Box', '', M18]] },
    ] },
  { slug: 'unigold-pastry-margarine', name: 'UniGold Pastry Margarine', hidden: true, range: 'fat', logo: 'unigold', cut: 'unigold', bg: '#f6d9c4', photo: 'p-croissants',
    line: 'Good puff, good flake, and no cracking during lamination.', items: [pastry] },
  { slug: 'butter-cup', say: ['Simply butter.', 'زبدة، وكفى.'], tall: 't-buttercup', name: 'Buttercup', range: 'fat', logo: 'buttercup', cut: 'buttercup', bg: '#d8e3f5', photo: 'p-cake',
    line: 'Unsalted pure butter from New Zealand cow’s milk.',
    items: [{ title: 'Pure butter', tag: '99.9% milk fat', img: 'n-buttercup',
      text: 'Unsalted pure butter from New Zealand cow’s milk: 99.9% milk fat, derived from AMF, with a real buttery taste. Guaranteed to be of the highest pure quality and, as a result, excellent for baking and cooking.',
      application: 'Exclusively for baking croissants, all types of confectioneries and puff pastries.',
      rows: [['1018', 'Buttercup sheet, unsalted', '2 kg × 5 = 10 kg', 'Box', '', M18], ['1019', 'Buttercup, unsalted', '2.5 kg × 10 = 25 kg', 'Box', '', M18]] }] },
  { slug: 'bakers-street', say: ['Where the morning’s bread begins.', 'من هنا يبدأ خبز الصباح.'], tall: 't-bakers', name: 'Baker’s Street', range: 'fat', logo: 'bakers-street', cut: 'bakers', bg: '#e4dcec', photo: 'p-dough',
    line: 'A creamy, silky butter blend for the bakery.',
    items: [{ title: 'Blended butter', tag: 'Trans fat free', img: 'n-bakers', ...blend,
      rows: [['1022', 'Baker’s Street blended butter', '2.5 kg × 10 = 25 kg', 'Box', '', M18]] }] },
  { slug: 'hanan', say: ['Taste, with tenderness.', 'طعمٌ كلّه حنان.'], tall: 't-hanan-ghee', name: 'Hanan Butter Blend & Ghee', short: 'Hanan', range: 'fat', logo: 'hanan', cut: 'hanan-ghee', bg: '#f3cfa6', photo: 'p-chicken',
    line: 'Butter blend for bakers, vegetable ghee for the family table.',
    items: [
      { title: 'Hanan butter blend', tag: 'Trans fat free', img: 'n-hanan-butter', ...blend, rows: [['', 'Hanan butter blend', '1 × 25 kg = 25 kg', '', '', M18]] },
      { title: 'Hanan pure vegetable ghee', img: 'n-hanan-ghee',
        text: 'Pure vegetable ghee is crafted from vegetable palm-base oil and soybean oil. This process solidifies the oils, mimicking the texture of traditional ghee without any dairy content. Despite lacking milk solids and lactose, it contains trans fats due to hydrogenation. Manufacturers often fortify it with vitamins and antioxidants, and may add flavourings and preservatives for taste and longevity. While suitable for lactose-intolerant individuals and vegans, moderation is key due to its fat content and trans fat concerns. Health experts advise limiting intake of hydrogenated oils to mitigate potential health risks, promoting mindful consumption of vegetable ghee.',
        rows: [['1027', 'Vegetable ghee with butter flavour', '14 kg', 'Tin', '', M18], ['1028', 'Vegetable ghee with butter flavour', '12 × 900 g', 'Box', '', M18]] }] },
  { slug: 'linda-pure-butter-ghee', say: ['Sweets made with love.', 'حلويات بطعم المحبة.'], tall: 't-linda', name: 'Linda Pure Butter Ghee', short: 'Linda', range: 'fat', logo: 'linda', cut: 'linda-range', bg: '#cfe5cf', photo: 'baklava',
    line: 'Pure cow’s-milk ghee for the finest sweets.',
    items: [{ title: 'Pure butter ghee', tag: 'No preservatives', img: 'n-linda',
      text: 'Made from cow’s milk originating from New Zealand, 99.9%. A perfect creamy texture with a high pure-ghee aroma, free from any preservatives.',
      application: 'Best for all Arabic and Asian sweets, for all baking purposes, and for all cooking.',
      rows: [['1024', 'Linda pure ghee', '15 Ltr', 'Tin', '', M18], ['1025', 'Linda pure ghee', '12 × 800 g', 'Tin', '', M18], ['1026', 'Linda pure ghee', '24 × 400 g', 'Tin', '', M18]] }] },
  { slug: 'saba-vegetable-ghee', say: ['The taste grandmother knew.', 'الطعم الذي عرفته الجدات.'], tall: 't-saba-ghee', name: 'Saba Breeze', range: 'fat', logo: 'saba', cut: 'saba-ghee', bg: '#efe3a3', photo: 'p-biryani',
    line: 'The authentic taste of the old, traditional ghee.',
    items: [
      { title: 'Saba vegetable ghee', tag: 'Trans fat free', img: 'n-saba-ghee',
        text: 'Trans fat free and derived from palm-base blends, it is high quality and has a great, authentic fenugreek and smoky taste, the same as the old traditional ghee. Saba ghee is suitable for all foods and various desserts. It gives food a bright colour, a creamy texture and an irresistible taste.',
        rows: [['1033', 'Saba vegetable ghee', '14 kg', 'Tin', '', M18], ['1034', 'Saba vegetable ghee', '6 kg', 'Tin', '', M18], ['1035', 'Saba vegetable ghee', '12 × 900 g', 'Box', '', M18], ['1036', 'Saba vegetable ghee', '24 × 450 g', 'Box', '', M18]] },
      { title: 'Saba margarine', img: 'n-saba-margarine', video: 'butter',
        text: 'Margarine primarily comprises vegetable oils like soybean, palm or sunflower oil, hydrogenated for solidity. It often includes water, salt, emulsifiers, flavourings and preservatives. Modern margarines aim to reduce trans fats. Some variants add vitamins A and D. Unlike butter, margarine is plant-based, offering an alternative for those avoiding animal products.',
        rows: [['1029', 'Saba margarine', '14 kg', 'Tin', '', M18], ['1030', 'Saba margarine', '6 kg', 'Tin', '', M18], ['1031', 'Saba margarine', '12 × 900 g', 'Box', '', M18], ['1032', 'Saba margarine', '24 × 450 g', 'Box', '', M18]] },
      { title: 'Saba vegetable ghee with fenugreek', img: 'n-saba-fenugreek', video: 'ghee',
        text: 'Vegetable ghee with fenugreek combines vegetable oils, such as palm or soybean oil, with fenugreek seeds for flavour and aroma. Fenugreek adds a distinct taste profile to the ghee, enhancing dishes with its nutty, slightly bitter flavour. This variant offers a plant-based alternative to traditional ghee with added herbal notes.',
        rows: [['1037', 'Saba vegetable ghee with fenugreek', '14 kg', 'Tin', '', M18], ['1038', 'Saba vegetable ghee with fenugreek', '6 kg', 'Tin', '', M18], ['1039', 'Saba vegetable ghee with fenugreek', '12 × 900 g', 'Box', '', M18], ['1040', 'Saba vegetable ghee with fenugreek', '24 × 450 g', 'Box', '', M18]] }] },

  { slug: 'hananoil', say: ['For every pot, every day.', 'لكل قدر، كل يوم.'], tall: 't-hanan-oil', name: 'Hanan Cooking Oil', short: 'Hanan', range: 'oil', logo: 'hanan', cut: 'hanan-sfo', bg: '#ffd43a', photo: 'p-sunflower-basket',
    line: 'Sunflower, canola and corn, for every day’s cooking.',
    items: [
      { title: 'Hanan pure sunflower oil', img: 'n-hanan-oil', text: sfoBlend },
      { title: 'Hanan pure canola oil', img: 'n-hanan-canola', text: 'A versatile oil, with the lowest saturated fatty acids and the highest monounsaturated fatty acids. It has the additional benefit of omega-3 fatty acids, which the human body cannot synthesise. It helps meet the RDA of omega-3 fatty acids that strengthen the body’s immune system to fight against diseases. Because of its excellent composition, it is highly recommended for a healthy and sturdy heart.' },
      { title: 'Hanan pure corn oil', img: 'n-hanan-corn', text: cornBlend }],
    rows: [['1001', 'Hanan pure sunflower oil', '1.5 Ltr × 6', 'Box', '90', Y2], ['1002', 'Hanan sunflower oil + olive oil', '1.5 Ltr × 6', 'Box', '90', Y2], ['1003', 'Hanan pure sunflower oil', '5 Ltr × 4', 'Box', '48', Y2], ['1004', 'Hanan sunflower oil + olive oil', '5 Ltr × 4', 'Box', '48', Y2], ['1005', 'Hanan pure canola oil', '17 Ltr', 'Tin', '60', Y2], ['1006', 'Hanan creamy vegetable ghee', '15 kg', 'Box', '60', Y2], ['1007', 'Hanan creamy vegetable ghee', '12 × 900 g', 'Box', '64', Y2]] },
  { slug: 'lamia-cooking-oil', say: ['Gather them round the table.', 'اجمعهم حول المائدة.'], tall: 't-lamia', name: 'Lamia Cooking Oil', short: 'Lamia', range: 'oil', logo: 'lamia', cut: 'lamia-1', bg: '#ffb733', wide: 'w-lamia',
    line: 'From sunflower and corn to virgin olive.',
    items: [
      { title: 'Lamia pure sunflower oil', img: 'n-lamia-sfo', text: sfoBlend },
      { title: 'Lamia pure corn oil', img: 'n-lamia-corn', text: cornBlend },
      { title: 'Lamia blended corn cooking oil', img: 'n-i-corn-lamia', text: 'Blended corn cooking oil is a mixture of corn oil with other vegetable oils, designed to offer a versatile cooking medium. It combines the nutritional benefits of corn oil, rich in polyunsaturated fats and vitamin E, with the characteristics of other oils to improve flavour, smoke point and cost-effectiveness. This blend aims to provide a healthier alternative to single-source oils, suitable for frying, baking and salad dressings. Its content is tailored to reduce saturated fat levels while enhancing the oil’s utility in various culinary applications.' },
      { title: 'Lamia virgin olive oil', img: 'n-i-olive', text: 'Virgin olive oil, celebrated for its rich flavour and health benefits, is a staple in Mediterranean cuisine. Extracted via mechanical means without the use of chemicals or excessive heat, it preserves the olives’ natural taste and nutritional content, including antioxidants and heart-healthy monounsaturated fats. Ideal for dressing salads, drizzling over dishes and low-heat cooking, virgin olive oil is a versatile ingredient that enhances food with its distinct, fruity aroma and taste. It’s a healthier choice for culinary enthusiasts looking to add depth and nutrition to their meals.' }],
    rows: [['1001', 'Lamia pure sunflower oil', '1.5 Ltr × 6', 'Box', '', Y2], ['1002', 'Lamia pure corn oil', '1.5 Ltr × 6', 'Box', '', Y2], ['1003', 'Lamia blended corn cooking oil', '1.5 Ltr × 6', 'Box', '', Y2], ['1004', 'Lamia virgin olive oil', '17 Ltr', 'Tin', '', Y2], ['1005', 'Lamia virgin olive oil', '10 Ltr', 'Tin', '', Y2]] },
  { slug: 'z-light', say: ['Let the food do the talking.', 'دع الطعام يتحدث.'], tall: 't-zlight', name: 'Z-light', range: 'oil', logo: 'z-light', cut: 'z-light', bg: '#cfe0ff', photo: 'p-zlight', yt: 'n32YwO9cAgE',
    line: 'Light texture. Neutral taste. High smoke point.',
    items: [
      { title: 'Z-light pure sunflower oil', img: 'n-zlight', text: 'Pure sunflower oil is celebrated for its light taste and health benefits, making it a favourite for culinary enthusiasts. Extracted from sunflower seeds, this oil is rich in vitamin E and low in saturated fats, promoting heart health and cholesterol management. Its high smoke point ensures it’s perfect for frying, baking and salad dressings, without overpowering the natural flavours of food. Ideal for those seeking a healthy cooking oil option, pure sunflower oil is a versatile choice for any kitchen.' },
      { title: 'Z-light pure corn oil', img: 'n-i-corn-z', text: 'Pure corn oil, extracted from the germ of corn kernels, stands out for its high nutritional value and versatility in the kitchen. It’s renowned for its high smoke point, making it ideal for frying, sautéing and baking without compromising food’s natural flavours. Rich in essential fatty acids, vitamin E and phytosterols, pure corn oil supports heart health and cholesterol management. Its light texture and neutral taste make it a preferred choice for dressings and marinades, catering to health-conscious consumers seeking a blend of utility and wellness in their cooking oils.' }],
    rows: [['1008', 'Z-light pure sunflower oil', '1.5 Ltr × 6', 'Box', '90', Y2], ['1009', 'Z-light pure corn oil', '17 Ltr', 'Tin', '60', Y2]] },
  { slug: 'khlood-cooking-oil', say: ['Turn up the heat.', 'ارفع الحرارة.'], tall: 't-khlood', name: 'Khlood Palm Olein', short: 'Khlood', range: 'oil', logo: 'khlood', cut: 'khlood', bg: '#f7a63b', video: 'wok', wide: 'w-khlood',
    line: 'Stable at high heat, for serious frying.',
    items: [
      { title: 'Khlood palm olein', img: 'n-khlood', text: 'Palm olein, a liquid fraction of palm oil, is widely used in cooking and food manufacturing due to its stable high-heat properties and balanced nutritional profile. Rich in unsaturated fats and vitamin E, it’s a popular choice for frying, baking and food processing. Its light texture and neutral flavour do not overpower the taste of food, making it a versatile ingredient in various cuisines. Palm olein is also valued for its economic efficiency and sustainable sourcing options, aligning with health-conscious and environmentally aware consumer preferences.' },
      { title: 'Khlood pure palm olein', img: 'n-i-palm', text: 'Pure palm olein is a refined vegetable oil known for its versatility and stability under high temperatures, making it ideal for frying, baking and food processing. Extracted from the fruit of the oil palm, it boasts a light texture and neutral taste, ensuring it doesn’t alter the flavour of foods. Rich in unsaturated fats and vitamin E, pure palm olein is a healthier choice for cooking, contributing to a balanced diet. It’s also economically efficient and can be sustainably sourced, aligning with environmental and nutritional goals.' },
      { title: 'Khlood RBD palm olein oil', img: 'n-i-oil', text: 'RBD (refined, bleached and deodorised) palm olein oil is a high-quality cooking oil derived from the fruit of the oil palm. It undergoes an extensive refining process to remove impurities, resulting in a clear, light oil that is ideal for frying due to its high smoke point and stability. RBD palm olein oil is favoured for its neutral flavour, ensuring that the natural taste of food is preserved. It is also rich in vitamin E and free from cholesterol, making it a healthier choice for consumers seeking nutritious cooking options.' }],
    rows: [['', 'Khlood palm olein, tin', '17 Ltr × 1', '', '90', Y2], ['', 'Khlood pure palm olein', '1.5 Ltr × 6', '', '90', Y2], ['', 'Khlood RBD palm olein oil, jerry can', '20 Ltr × 1', '', '48', Y2], ['', 'Khlood pure palm olein, in cartons (BIB)', '17 Ltr × 1', '', '48', Y2]] },
  { slug: 'frai-nakhil', say: ['Listen to that crunch.', 'اسمع القرمشة.'], tall: 't-nakhil', name: 'Frai Nakhil', range: 'oil', logo: null, cut: 'nakhil', bg: '#dcec5a', photo: 'p-nakhil', wide: 'p-palms',
    line: 'Palm olein in three sizes, from bottle to jerry can.',
    items: [{ title: 'Frai Nakhil palm olein', img: 'n-nakhil', text: 'Palm olein for the kitchen, available in a 1.5-litre bottle, a 5-litre can and a 20-litre jerry can.' }],
    rows: [['1010', 'Frai Nakhil palm olein', '1.5 Ltr × 6', 'Box', '90', Y2], ['1011', 'Frai Nakhil palm olein', '5 Ltr', 'Tin', '48', Y2], ['1012', 'Frai Nakhil palm olein', '20 Ltr', 'Tin', '54 / 64', Y2]] },
  { slug: 'ufvo-oil', say: ['From our factory to your kitchen.', 'من مصنعنا إلى مطبخك.'], tall: 't-uf-sunflower', name: 'UFVO Oil', range: 'oil', logo: 'ufvo', cut: 'uf-sunflower', bg: '#ffc914', wide: 'w-ufvo', yt: 'n32YwO9cAgE',
    line: 'Refined, bleached and deodorised, under our own name.',
    items: [
      { title: 'UFVO pure RBD sunflower oil', img: 'n-uf-sunflower', text: 'Pure RBD (refined, bleached and deodorised) sunflower oil is a premium-quality oil, known for its light texture and neutral taste, making it perfect for a wide range of culinary applications. This high smoke point oil is ideal for frying, baking and salad dressings, ensuring dishes are cooked perfectly without any overpowering flavours. Rich in vitamin E and low in saturated fats, it’s a heart-healthy choice for consumers prioritising wellness. Its refinement process ensures purity and stability, offering a versatile, nutritious option for everyday cooking.' },
      { title: 'UFVO pure RBD soybean oil', img: 'n-uf-soy', text: 'Pure RBD soybean oil is a highly refined oil, perfect for various cooking methods, including frying, baking and as a salad dressing base. Its neutral flavour and high smoke point make it a versatile kitchen staple. This oil is rich in polyunsaturated fats, beneficial for heart health, and contains vitamin E, an antioxidant that supports skin health. The RBD process ensures the oil is free from impurities, offering a clean, consistent quality for culinary use. It’s an ideal choice for those seeking a healthy, all-purpose cooking oil.' }] },
  { slug: 'ghoson-alsham', say: ['An olive branch for your table.', 'غصن زيتون على مائدتك.'], tall: 't-ghoson', name: 'Ghoson Alsham', range: 'oil', logo: 'ghoson', cut: 'ghoson-range', bg: '#cdd68a', photo: 'p-olive', wide: 'w-olive',
    line: 'Extra virgin olive oil, cold-pressed.',
    items: [{ title: 'Extra virgin olive oil', tag: 'Cold-pressed', img: 'n-ghoson',
      text: 'Extra virgin olive oil, the highest quality of olive oil, is celebrated for its unmatched taste and health benefits. Cold-pressed from olives without using heat or chemicals, it retains the true essence of the olive, including its rich flavour, aroma and nutritional content. High in antioxidants and heart-healthy monounsaturated fats, it is ideal for dressing salads, dipping bread or finishing dishes. Extra virgin olive oil is not just a cooking ingredient but a cornerstone of a healthy lifestyle, embodying the essence of Mediterranean cuisine.' }],
    rows: [['1013', 'Ghoson Alsham olive oil', '10 Ltr', 'Tin', '100', Y2], ['1014', 'Ghoson Alsham olive oil', '4 Ltr × 5', 'Box', '48', Y2], ['1015', 'Ghoson Alsham olive oil', '12 Ltr × 1', 'Box', '60', Y2], ['1016', 'Ghoson Alsham olive oil', '500 ml × 12', 'Box', '48', Y2], ['1017', 'Ghoson Alsham olive oil', '250 ml × 24', 'Box', '48', Y2]] },
];

export const company = {
  legal: 'United Flowers for Vegetable Oils Co. Ltd.', ar: 'شركة الزهور المتحدة للزيوت النباتية المحدودة',
  address: ['Jeddah Industrial City, Phase III', '5119, Al-Mahjar, Unit No. 1', 'Jeddah 22423 – 7990, KSA'],
  phone: '+966-12-268 2000', fax: '+966-12-637 0081', email: 'info@unitedflowers.biz',
  map: 'https://www.google.com/maps/embed?pb=!1m14!1m8!1m3!1d2258.3938007829943!2d39.2247886!3d21.4285347!3m2!1i1024!2i768!4f13.1!3m3!1m2!1s0x15c3c942806c7ae7%3A0x6077c08832b8fcc1!2sUnited%20Flowers%20for%20Vegetable%20Oils%2C%20Co.%20Ltd.!5e1!3m2!1sen!2sin!4v1708773764289!5m2!1sen!2sin',
  place: 'https://maps.google.com/?cid=6951236241068719297',
};

// dishes for the catalogue and the home page's "What are you cooking?": the picture is scenes/dishes.py d_<id>; picks: [page, product, cut-out picture], each backed by that product's own description
export const dishes = [
  { id: 'popcorn', name: ['Popcorn', 'فشار'], say: ['Pop goes the evening.', 'سهرة تفرقع فرحًا.'], c: '#ff9a86', picks: [['hananoil', 'Hanan pure corn oil', 'hanan-corn']] },
  { id: 'donuts', name: ['Doughnuts', 'دونات'], say: ['Golden outside, cloud inside.', 'ذهبية كالشمس، طرية كالغيم.'], c: '#ffb6d2', picks: [['unigold-croissant-margarine-sheets', 'Liquid shortening', 'shortening'], ['khlood-cooking-oil', 'Khlood palm olein', 'khlood']] },
  { id: 'cookies', name: ['Cookies', 'كوكيز'], say: ['Still warm. Almost gone.', 'ما زالت دافئة، وكادت تنتهي.'], c: '#93dcd4', picks: [['bakers-street', 'Baker’s Street', 'bakers'], ['hanan', 'Hanan butter blend', 'hanan-butter']] },
  { id: 'pancakes', name: ['Pancakes', 'بان كيك'], say: ['Stack up the morning.', 'صباحٌ من طبقات.'], c: '#a9d2ff', picks: [['hanan', 'Hanan butter blend', 'hanan-butter']] },
  { id: 'kunafa', name: ['Kunafa', 'كنافة'], say: ['The sweetest reason to gather.', 'أحلى سببٍ للاجتماع.'], c: '#ffcb74', picks: [['linda-pure-butter-ghee', 'Linda', 'linda-range'], ['saba-vegetable-ghee', 'Saba vegetable ghee', 'saba-ghee']] },
  { id: 'salad', name: ['Salad', 'سلطة'], say: ['Green, golden, fresh.', 'أخضر وذهبي وطازج.'], c: '#d3eca0', picks: [['ghoson-alsham', 'Ghoson Alsham', 'ghoson-range'], ['z-light', 'Z-light pure sunflower oil', 'z-light']] },
  { id: 'eggs', name: ['Fried eggs', 'بيض مقلي'], say: ['Sunshine on a plate.', 'شمس الصباح في طبقك.'], c: '#ffe384', picks: [['hananoil', 'Hanan pure sunflower oil', 'hanan-sfo'], ['ufvo-oil', 'UFVO pure RBD sunflower oil', 'uf-sunflower']] },
  { id: 'falafel', name: ['Falafel', 'فلافل'], say: ['Crisp to the last bite.', 'مقرمشة حتى آخر لقمة.'], c: '#f5bd8c', picks: [['frai-nakhil', 'Frai Nakhil', 'nakhil'], ['khlood-cooking-oil', 'Khlood palm olein', 'khlood']] },
];

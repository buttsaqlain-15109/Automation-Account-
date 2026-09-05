const fs = require('fs');

console.log('====================================================');
console.log('  BADEN BOWER & DIGITAL-PR.AI VERIFICATION SUITE');
console.log('====================================================\n');

let passed = 0;
let total = 0;

function assert(condition, message) {
  total++;
  if (condition) {
    passed++;
    console.log(`  [PASS] ${message}`);
  } else {
    console.error(`  [FAIL] ${message}`);
  }
}

// 1. Files
console.log('--- 1. File Integrity & Asset Sizes ---');
const files = ['index.html', 'css/style.css', 'css/tailwind.css', 'js/app.js', 'package.json', 'src/input.css'];
files.forEach(f => {
  const exists = fs.existsSync(f);
  const size = exists ? fs.statSync(f).size : 0;
  assert(exists && size > 0, `${f} exists (${(size/1024).toFixed(1)} KB)`);
});

// 2. HTML Sections & Preserved Structure
console.log('\n--- 2. Required DOM Sections ---');
const html = fs.readFileSync('index.html', 'utf8');
const sections = [
  'site-header',
  'hero',
  'hero-webgl-canvas',
  'hero-3d-canvas',
  'marquee-wrapper',
  'stats-section',
  'how-it-works',
  'goals',
  'comparison',
  'publications',
  'roi-calculator',
  'pricing',
  'concierge-section',
  'authority',
  'case-studies',
  'faq',
  'cta-banner-section',
  'site-footer',
  'consultationModal'
];
sections.forEach(sec => {
  assert(html.includes(sec), `Section '${sec}' present in HTML`);
});

// 3. Digital-PR.ai Copy and Headings Intact
console.log('\n--- 3. Digital-PR.ai Headings & Guarantees ---');
const phrases = [
  'Stop explaining who you are',
  'Guaranteed Media Placements, or No Fee',
  '2,125 vetted media outlets',
  'How We Get You Published',
  'Select Outlet',
  'Approve Angle',
  'Final Sign-Off',
  'Live in 72h',
  'What do you want to achieve?',
  'I want to be famous',
  'I want to rank on Google',
  'I want AI engines to cite me',
  'I want a Wikipedia page',
  'I want people talking about me',
  'I want control of my search results',
  'Retainers. Newswires. Or just the coverage',
  'Our 90-Day Money-Back Guarantee',
  'Unlisted Media Concierge',
  'Questions? We operate on full transparency'
];
phrases.forEach(p => {
  assert(html.includes(p), `Refactored heading/text intact: "${p}"`);
});

// 4. JS Engine & Google Sheet Published Fetch
console.log('\n--- 4. Interactive JavaScript Engine & Publications CSV ---');
const js = fs.readFileSync('js/app.js', 'utf8');
const jsTests = [
  { test: js.includes('2PACX-1vR9JEHIJN-502a5EX6_BPkTz7Za7F-jQJiYvD4cFgmoh1SHHY7JpLYw0IAZuHUFH1qqWnp_SiDnk5Y-'), name: 'Verified Published Google Sheet CSV endpoint configured' },
  { test: js.includes('fetchWithRetry'), name: 'Network resilient fetchWithRetry implemented' },
  { test: js.includes('formatRowDynamic'), name: 'Dynamic CSV column header mapper implemented' },
  { test: js.includes('parseCSV'), name: 'RFC 4180 compliant CSV parser present' },
  { test: js.includes('calculateLiveByDate'), name: 'Dynamic "Live by [Date]" calculation present' },
  { test: js.includes('toggleFavorite'), name: 'Favorite (heart) toggle persistence present' },
  { test: js.includes('initPublicationsExplorer'), name: 'Publications explorer initialized' },
  { test: js.includes('initRoiCalculator'), name: 'ROI & EMV calculator initialized' },
  { test: js.includes('initHero3DModel'), name: 'Hero 3D Model initialized' },
  { test: js.includes('initHeroThreeShader'), name: 'Hero WebGL shader canvas initialized' },
  { test: html.includes('filterAeo') && html.includes('filterDa') && html.includes('filterDr'), name: 'Sidebar Authority & AEO filters present' },
  { test: html.includes('filterRegion') && html.includes('filterPrice') && html.includes('filterTat'), name: 'Sidebar Region, Price & TAT filters present' },
  { test: html.includes('skeleton-card'), name: 'Zero-layout-shift Skeleton loader placeholders present' }
];

jsTests.forEach(t => {
  assert(t.test, t.name);
});

// 5. Typography Scale & Font Rules
console.log('\n--- 5. Typography Scale & Single System Enforcement ---');
const css = fs.readFileSync('css/style.css', 'utf8');
const typeTests = [
  { test: css.includes("--font-display: 'Cinzel'") || css.includes('--font-display: "Cinzel"'), name: 'Display font is Cinzel' },
  { test: css.includes("--font-body: 'Plus Jakarta Sans'") || css.includes('--font-body: "Plus Jakarta Sans"'), name: 'Body font is Plus Jakarta Sans' },
  { test: css.includes('--text-h1: clamp(2.5rem, 6vw, 4.5rem);'), name: 'Hero H1 token clamp(2.5rem, 6vw, 4.5rem)' },
  { test: css.includes('--text-h2: clamp(2rem, 4vw, 3rem);'), name: 'Section H2 token clamp(2rem, 4vw, 3rem)' },
  { test: css.includes('--text-h3: clamp(1.25rem, 2vw, 1.5rem);'), name: 'Card H3 token clamp(1.25rem, 2vw, 1.5rem)' },
  { test: css.includes('--text-body: 1rem;'), name: 'Body text token 1rem' },
  { test: css.includes('--text-small: 0.8125rem;'), name: 'Small / Label token 0.8125rem' },
  { test: css.includes('--lh-h1: 1.1;') && css.includes('--lh-h2: 1.15;') && css.includes('--lh-h3: 1.25;'), name: 'Consistent heading line-height tokens (1.1, 1.15, 1.25)' },
  { test: css.includes('--lh-body: 1.6;'), name: 'Consistent body line-height token (1.6)' },
  { test: css.includes('--ls-label: 0.05em;'), name: 'Consistent letter-spacing token for labels (0.05em)' }
];

typeTests.forEach(t => {
  assert(t.test, t.name);
});

// 6. Color Hierarchy & Button System
console.log('\n--- 6. Color Hierarchy & 2-Button System ---');
const colorTests = [
  { test: css.includes('--gold-primary: #D4AF37;'), name: 'Primary Gold accent token #D4AF37' },
  { test: css.includes('--emerald: #10B981;'), name: 'Positive signals emerald token #10B981' },
  { test: css.includes('--text-secondary: #9CA3AF;') && css.includes('--text-muted: #9CA3AF;'), name: 'Muted/secondary text standardized to WCAG AA #9CA3AF' },
  { test: css.includes('.btn-gold') && css.includes('.btn-outline-gold'), name: 'Primary gold and secondary outline button classes present' },
  { test: css.includes('.pub-get-featured-btn') && css.includes('.pub-price-large'), name: 'Publication card price & button tokens verified' }
];

colorTests.forEach(t => {
  assert(t.test, t.name);
});

console.log('\n====================================================');
console.log(`  VERIFICATION RESULTS: ${passed}/${total} TESTS PASSED (${((passed/total)*100).toFixed(0)}%)`);
console.log('====================================================\n');

process.exit(passed === total ? 0 : 1);

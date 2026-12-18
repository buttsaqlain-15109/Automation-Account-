/**
 * GrokXSEO | Interactive Engine
 */

document.addEventListener('DOMContentLoaded', () => {
  initAlwayzzDrawer();
  initQuantumStage();
  initEntranceAnimation();
  initQuantumNav();
  initNavbar();
  initPublicationsExplorer();
  initRoiCalculator();
  initPricingToggle();
  initFaqAccordion();
  initConsultationModal();
  initStatsCounter();
  initWorldClocks();
  initScrollReveal();
  initCookieConsentAndAnalytics();
  initDarkMode();
  initHeroInteraction();
  initStickyJumpBar();
});

/* ==========================================================================
   0. Alwayzz Full-Screen Menu Drawer Engine
   ========================================================================== */
function initAlwayzzDrawer() {
  const menuBtn = document.getElementById('alwayzzMenuBtn');
  const drawer = document.getElementById('alwayzzDrawer');
  const menuText = document.getElementById('alwayzzMenuText');
  if (!menuBtn || !drawer) return;

  function toggleDrawer(open) {
    const isOpen = drawer.classList.contains('open');
    const shouldOpen = open !== undefined ? open : !isOpen;

    menuBtn.classList.toggle('active', shouldOpen);
    menuBtn.setAttribute('aria-expanded', shouldOpen ? 'true' : 'false');
    drawer.classList.toggle('open', shouldOpen);
    drawer.setAttribute('aria-hidden', shouldOpen ? 'false' : 'true');
    if (menuText) {
      menuText.textContent = shouldOpen ? 'Close' : 'Menu';
    }

    document.body.style.overflow = shouldOpen ? 'hidden' : '';
  }

  menuBtn.addEventListener('click', (e) => {
    e.stopPropagation();
    toggleDrawer();
  });

  drawer.querySelectorAll('.alwayzz-drawer-link').forEach(link => {
    link.addEventListener('click', () => {
      toggleDrawer(false);
    });
  });

  document.addEventListener('keydown', (e) => {
    if (e.key === 'Escape' && drawer.classList.contains('open')) {
      toggleDrawer(false);
    }
  });
}

/* ==========================================================================
   1. Quantum² Stage Fit-Scaling Engine & Layout
   ========================================================================== */
function initQuantumStage() {
  const stage = document.getElementById('stage');
  if (!stage) return;

  function handleResize() {
    if (window.innerWidth < 940) {
      stage.style.transform = '';
      stage.style.width = '';
      stage.style.height = '';
      stage.style.left = '';
      stage.style.top = '';
      document.documentElement.style.removeProperty('--dsk-card-s');
      document.documentElement.style.removeProperty('--dsk-band-dy');
      document.documentElement.style.removeProperty('--dsk-hero-dy');
      return;
    }

    const vw = window.innerWidth;
    const vh = window.innerHeight;
    const STAGE_W = 1290;
    const STAGE_H = 860;
    const s = Math.min(vh / STAGE_H, vw / 960);
    const W = vw / s;
    const H = vh / s;
    const heroDy = Math.max(0, (H - STAGE_H) * 0.15);
    const bandDy = Math.max(0, (H - STAGE_H) * 0.45);
    const cardS = Math.min(1.15, Math.max(0.85, 1 + (H - STAGE_H) * 0.0005));

    stage.style.transform = `translate(-50%, -50%) scale(${s})`;
    stage.style.width = `${STAGE_W}px`;
    stage.style.height = `${STAGE_H}px`;
    stage.style.left = '50%';
    stage.style.top = '50%';

    document.documentElement.style.setProperty('--dsk-card-s', cardS);
    document.documentElement.style.setProperty('--dsk-band-dy', `${bandDy}px`);
    document.documentElement.style.setProperty('--dsk-hero-dy', `${heroDy}px`);
  }

  handleResize();

  window.addEventListener('resize', handleResize);
  window.addEventListener('orientationchange', handleResize);
  if (window.visualViewport) {
    window.visualViewport.addEventListener('resize', handleResize);
  }
  window.addEventListener('pageshow', handleResize);
  if (document.fonts && document.fonts.ready) {
    document.fonts.ready.then(handleResize);
  }
}

/* ==========================================================================
   2. Quantum² Entrance Animation Timeline
   ========================================================================== */
function initEntranceAnimation() {
  if (window.matchMedia('(prefers-reduced-motion: reduce)').matches) {
    document.documentElement.dataset.enter = 'done';
    return;
  }

  let started = false;
  function runTimeline() {
    if (started) return;
    started = true;
    requestAnimationFrame(() => {
      requestAnimationFrame(() => {
        document.documentElement.dataset.enter = 'run';
      });
    });
  }

  if (document.fonts && document.fonts.ready) {
    document.fonts.ready.then(runTimeline).catch(runTimeline);
  } else {
    runTimeline();
  }

  // 1200ms fallback guarantee
  setTimeout(runTimeline, 1200);

  // Transition to 'done' state when card finishes or after max duration
  const card = document.querySelector('.quantum-card');
  if (card) {
    card.addEventListener('animationend', () => {
      document.documentElement.dataset.enter = 'done';
    }, { once: true });
  }
  setTimeout(() => {
    document.documentElement.dataset.enter = 'done';
  }, 3000);
}

/* ==========================================================================
   3. Quantum² Floating Nav & Mobile Dropdown
   ========================================================================== */
function initQuantumNav() {
  const burger = document.getElementById('quantumBurger');
  const dropdown = document.getElementById('quantumDropdown');
  if (!burger || !dropdown) return;

  function toggleMenu(open) {
    const isOpen = dropdown.classList.contains('open');
    const shouldOpen = open !== undefined ? open : !isOpen;

    burger.classList.toggle('active', shouldOpen);
    burger.setAttribute('aria-expanded', shouldOpen ? 'true' : 'false');
    dropdown.classList.toggle('open', shouldOpen);
    dropdown.setAttribute('aria-hidden', shouldOpen ? 'false' : 'true');

    if (window.innerWidth < 940) {
      document.body.style.overflow = shouldOpen ? 'hidden' : '';
    }
  }

  burger.addEventListener('click', (e) => {
    e.stopPropagation();
    toggleMenu();
  });

  dropdown.querySelectorAll('a, button').forEach(item => {
    item.addEventListener('click', () => {
      toggleMenu(false);
    });
  });

  document.addEventListener('click', (e) => {
    if (!burger.contains(e.target) && !dropdown.contains(e.target)) {
      toggleMenu(false);
    }
  });

  document.addEventListener('keydown', (e) => {
    if (e.key === 'Escape' && dropdown.classList.contains('open')) {
      toggleMenu(false);
    }
  });

  window.addEventListener('resize', () => {
    if (window.innerWidth >= 940 && dropdown.classList.contains('open')) {
      toggleMenu(false);
    }
  });
}

function initNavbar() {
  const mobileMenuBtn = document.getElementById('mobileMenuBtn');
  const mobileNavDrawer = document.getElementById('mobileNavDrawer');
  const mobileBackdrop = document.getElementById('mobileBackdrop');
  const hamburgerIcon = document.getElementById('hamburgerIcon');
  const closeIcon = document.getElementById('closeIcon');
  const mobileNavLinks = document.querySelectorAll('.mobile-nav-item');

  if (!mobileMenuBtn || !mobileNavDrawer) return;

  function toggleMobileMenu(open) {
    const isOpen = mobileNavDrawer.classList.contains('menu-open');
    const shouldOpen = open !== undefined ? open : !isOpen;

    mobileNavDrawer.classList.toggle('menu-open', shouldOpen);
    mobileNavDrawer.setAttribute('aria-hidden', shouldOpen ? 'false' : 'true');
    mobileMenuBtn.setAttribute('aria-expanded', shouldOpen ? 'true' : 'false');
    document.body.classList.toggle('menu-locked', shouldOpen);
    document.body.style.overflow = shouldOpen ? 'hidden' : '';

    if (shouldOpen) {
      if (hamburgerIcon && closeIcon) {
        hamburgerIcon.classList.remove('opacity-100', 'rotate-0', 'scale-100');
        hamburgerIcon.classList.add('opacity-0', 'rotate-90', 'scale-50');
        closeIcon.classList.remove('opacity-0', '-rotate-90', 'scale-50');
        closeIcon.classList.add('opacity-100', 'rotate-0', 'scale-100');
      }
    } else {
      if (hamburgerIcon && closeIcon) {
        hamburgerIcon.classList.add('opacity-100', 'rotate-0', 'scale-100');
        hamburgerIcon.classList.remove('opacity-0', 'rotate-90', 'scale-50');
        closeIcon.classList.add('opacity-0', '-rotate-90', 'scale-50');
        closeIcon.classList.remove('opacity-100', 'rotate-0', 'scale-100');
      }
    }
  }

  mobileMenuBtn.addEventListener('click', (e) => {
    e.stopPropagation();
    toggleMobileMenu();
  });

  if (mobileBackdrop) {
    mobileBackdrop.addEventListener('click', () => {
      toggleMobileMenu(false);
    });
  }

  mobileNavLinks.forEach(link => {
    link.addEventListener('click', () => {
      toggleMobileMenu(false);
    });
  });

  document.addEventListener('keydown', (e) => {
    if (e.key === 'Escape' && mobileNavDrawer.classList.contains('menu-open')) {
      toggleMobileMenu(false);
    }
  });

  window.addEventListener('resize', () => {
    if (window.innerWidth >= 1024 && mobileNavDrawer.classList.contains('menu-open')) {
      toggleMobileMenu(false);
    }
  });
}


/* ==========================================================================
   2. Interactive Publications Directory (2,700+ listings)
   ========================================================================== */

const GOOGLE_SHEET_CSV_URL = 'data/publications.csv?v=3'; // same-origin full catalogue (no external sheet)
const CACHE_KEY_DATA = 'grokxseo_pub_cache_data_v7';
const CACHE_KEY_TIME = 'grokxseo_pub_cache_time_v7';
const CACHE_TTL_MS = 5 * 60 * 1000; // 5 minutes revalidation

// Curated official and verified high-res masthead logo mappings
const PUBLICATION_LOGO_MAP = {
  'medium': 'https://unavatar.io/medium.com',
  'msn': 'https://unavatar.io/msn.com',
  'business insider': 'https://unavatar.io/businessinsider.com',
  'business insider africa': 'https://unavatar.io/businessinsider.com',
  'markets insider': 'https://unavatar.io/businessinsider.com',
  'forbes': 'https://unavatar.io/forbes.com',
  'bloomberg': 'https://unavatar.io/bloomberg.com',
  'reuters': 'https://unavatar.io/reuters.com',
  'techcrunch': 'https://unavatar.io/techcrunch.com',
  'tech crunch': 'https://unavatar.io/techcrunch.com',
  'vogue': 'https://unavatar.io/vogue.com',
  'yahoo': 'https://unavatar.io/yahoo.com',
  'yahoo finance': 'https://unavatar.io/yahoo.com',
  'yahoo news': 'https://unavatar.io/yahoo.com',
  'usa today': 'https://unavatar.io/usatoday.com',
  'time': 'https://unavatar.io/time.com',
  'variety': 'https://unavatar.io/variety.com',
  'the independent': 'https://unavatar.io/independent.co.uk',
  'independent': 'https://unavatar.io/independent.co.uk',
  'independent.co.uk': 'https://unavatar.io/independent.co.uk',
  'entrepreneur': 'https://unavatar.io/entrepreneur.com',
  'inc': 'https://unavatar.io/inc.com',
  'inc.': 'https://unavatar.io/inc.com',
  'fast company': 'https://unavatar.io/fastcompany.com',
  'wired': 'https://unavatar.io/wired.com',
  'the verge': 'https://unavatar.io/theverge.com',
  'mashable': 'https://unavatar.io/mashable.com',
  'rolling stone': 'https://unavatar.io/rollingstone.com',
  'billboard': 'https://unavatar.io/billboard.com',
  'ap news': 'https://unavatar.io/apnews.com',
  'associated press': 'https://unavatar.io/apnews.com',
  'marketwatch': 'https://unavatar.io/marketwatch.com',
  'barron\'s': 'https://unavatar.io/barrons.com',
  'barrons': 'https://unavatar.io/barrons.com',
  'fortune': 'https://unavatar.io/fortune.com',
  'the hill': 'https://unavatar.io/thehill.com',
  'politico': 'https://unavatar.io/politico.com',
  'huffpost': 'https://unavatar.io/huffpost.com',
  'benzinga': 'https://unavatar.io/benzinga.com',
  'investing.com': 'https://unavatar.io/investing.com',
  'seeking alpha': 'https://unavatar.io/seekingalpha.com',
  'the guardian': 'https://unavatar.io/theguardian.com',
  'daily mail': 'https://unavatar.io/dailymail.co.uk',
  'the sun': 'https://unavatar.io/thesun.co.uk',
  'mirror': 'https://unavatar.io/mirror.co.uk',
  'daily mirror': 'https://unavatar.io/mirror.co.uk',
  'the telegraph': 'https://unavatar.io/telegraph.co.uk',
  'the times': 'https://unavatar.io/thetimes.co.uk',
  'financial times': 'https://unavatar.io/ft.com',
  'bbc': 'https://unavatar.io/bbc.co.uk',
  'cnn': 'https://unavatar.io/cnn.com',
  'cnbc': 'https://unavatar.io/cnbc.com',
  'fox news': 'https://unavatar.io/foxnews.com',
  'fox business': 'https://unavatar.io/foxbusiness.com',
  'axios': 'https://unavatar.io/axios.com',
  'gizmodo': 'https://unavatar.io/gizmodo.com',
  'engadget': 'https://unavatar.io/engadget.com',
  'cnet': 'https://unavatar.io/cnet.com',
  'zdnet': 'https://unavatar.io/zdnet.com',
  'venturebeat': 'https://unavatar.io/venturebeat.com',
  'cointelegraph': 'https://unavatar.io/cointelegraph.com',
  'coindesk': 'https://unavatar.io/coindesk.com',
  'decrypt': 'https://unavatar.io/decrypt.co',
  'beincrypto': 'https://unavatar.io/beincrypto.com',
  'bitcoin magazine': 'https://unavatar.io/bitcoinmagazine.com',
  'new york post': 'https://unavatar.io/nypost.com',
  'newsweek': 'https://unavatar.io/newsweek.com',
  'wsj': 'https://unavatar.io/wsj.com',
  'the wall street journal': 'https://unavatar.io/wsj.com',
  'the new york times': 'https://unavatar.io/nytimes.com',
  'nytimes': 'https://unavatar.io/nytimes.com',
  'the washington post': 'https://unavatar.io/washingtonpost.com',
  'washington post': 'https://unavatar.io/washingtonpost.com',
  'latimes': 'https://unavatar.io/latimes.com',
  'los angeles times': 'https://unavatar.io/latimes.com',
  'people': 'https://unavatar.io/people.com',
  'cosmopolitan': 'https://unavatar.io/cosmopolitan.com',
  'gq': 'https://unavatar.io/gq.com',
  'elle': 'https://unavatar.io/elle.com',
  'harper\'s bazaar': 'https://unavatar.io/harpersbazaar.com',
  'vanity fair': 'https://unavatar.io/vanityfair.com',
  'robb report': 'https://unavatar.io/robbreport.com',
  'sfgate': 'https://unavatar.io/sfgate.com',
  'chicago tribune': 'https://unavatar.io/chicagotribune.com',
  'boston globe': 'https://unavatar.io/bostonglobe.com',
  'digital journal': 'https://unavatar.io/digitaljournal.com',
  'international business times': 'https://unavatar.io/ibtimes.com',
  'ibtimes': 'https://unavatar.io/ibtimes.com',
  'hackernoon': 'https://unavatar.io/hackernoon.com',
  'techradar': 'https://unavatar.io/techradar.com',
  'pcmag': 'https://unavatar.io/pcmag.com'
};

// Root domain normalizer (e.g. markets.businessinsider.com -> businessinsider.com)
function getRootDomain(str) {
  if (!str) return '';
  let hostname = str.trim().toLowerCase()
    .replace(/^https?:\/\//, '')
    .replace(/^www\./, '')
    .split('/')[0]
    .split(':')[0];
  
  const parts = hostname.split('.');
  if (parts.length <= 2) return hostname;
  
  const secondToLast = parts[parts.length - 2];
  const last = parts[parts.length - 1];
  const specialTlds = ['co.uk', 'com.au', 'co.nz', 'org.uk', 'co.za', 'com.sg', 'com.ph', 'com.br', 'co.in', 'com.mx', 'co.jp', 'indiatimes.com'];
  const potentialSpecial = `${secondToLast}.${last}`;
  
  if (specialTlds.includes(potentialSpecial)) {
    if (parts.length >= 3) {
      return `${parts[parts.length - 3]}.${potentialSpecial}`;
    }
    return hostname;
  }
  
  return parts.slice(-2).join('.');
}

// Reusable publication logo resolver
function resolvePublicationLogo(name, rawUrl, domain) {
  const normName = (name || '').trim().toLowerCase();
  const rootDomain = getRootDomain(domain || rawUrl);
  
  // 1. Direct match in curated map by name or root domain
  if (PUBLICATION_LOGO_MAP[normName]) {
    const root = rootDomain || getRootDomain(PUBLICATION_LOGO_MAP[normName]);
    return {
      logoUrl: PUBLICATION_LOGO_MAP[normName],
      fallbackUrl: root ? `https://t1.gstatic.com/faviconV2?client=SOCIAL&type=FAVICON&fallback_opts=TYPE,SIZE,URL&url=https://${root}&size=128` : ''
    };
  }
  if (rootDomain && PUBLICATION_LOGO_MAP[rootDomain]) {
    return {
      logoUrl: PUBLICATION_LOGO_MAP[rootDomain],
      fallbackUrl: `https://t1.gstatic.com/faviconV2?client=SOCIAL&type=FAVICON&fallback_opts=TYPE,SIZE,URL&url=https://${rootDomain}&size=128`
    };
  }

  // 2. Multi-word prefix / suffix match for known brands (e.g., "Business Insider Africa" -> "business insider")
  for (const [key, mappedLogo] of Object.entries(PUBLICATION_LOGO_MAP)) {
    if (key.length >= 5 && (normName.startsWith(key + ' ') || normName.endsWith(' ' + key) || normName === key)) {
      const root = rootDomain || getRootDomain(key);
      return {
        logoUrl: mappedLogo,
        fallbackUrl: root ? `https://t1.gstatic.com/faviconV2?client=SOCIAL&type=FAVICON&fallback_opts=TYPE,SIZE,URL&url=https://${root}&size=128` : ''
      };
    }
  }

  // 3. Normalized root domain resolution for all listed publications
  if (rootDomain) {
    return {
      logoUrl: `https://unavatar.io/${rootDomain}`,
      fallbackUrl: `https://t1.gstatic.com/faviconV2?client=SOCIAL&type=FAVICON&fallback_opts=TYPE,SIZE,URL&url=https://${rootDomain}&size=128`
    };
  }

  return { logoUrl: '', fallbackUrl: '' };
}

// Reusable PublicationLogo component renderer
function renderPublicationLogo(pub) {
  const safeName = (pub && pub.name) ? String(pub.name).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;').replace(/'/g, '&#39;') : 'Media Outlet';
  const safeLogo = pub && pub.logoUrl && /^https?:\/\//i.test(pub.logoUrl) ? encodeURI(pub.logoUrl.trim()) : '';
  const safeFallback = pub && (pub.fallbackUrl || pub.faviconUrl) && /^https?:\/\//i.test(pub.fallbackUrl || pub.faviconUrl) ? encodeURI((pub.fallbackUrl || pub.faviconUrl).trim()) : '';

  const fallbackIconSvg = `
    <div class="pub-logo-fallback" style="display: none;">
      <svg class="pub-fallback-icon" width="26" height="26" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round">
        <path d="M4 22h16a2 2 0 0 0 2-2V4a2 2 0 0 0-2-2H8a2 2 0 0 0-2 2v16a2 2 0 0 1-2 2Zm0 0a2 2 0 0 1-2-2v-9c0-1.1.9-2 2-2h2"></path>
        <path d="M18 14h-8"></path>
        <path d="M15 18h-5"></path>
        <path d="M10 6h8v4h-8V6Z"></path>
      </svg>
    </div>
  `;

  if (safeLogo && safeLogo !== '#') {
    return `
      <div class="pub-logo-container">
        <img src="${safeLogo}" alt="${safeName} logo" class="pub-logo-img" loading="lazy" width="40" height="40"
             data-fallback-src="${safeFallback}" data-logo-fallback="1">
        ${fallbackIconSvg}
      </div>
    `;
  }

  if (safeFallback && safeFallback !== '#') {
    return `
      <div class="pub-logo-container">
        <img src="${safeFallback}" alt="${safeName} logo" class="pub-logo-img" loading="lazy" width="40" height="40"
             data-logo-fallback="1">
        ${fallbackIconSvg}
      </div>
    `;
  }

  return `
    <div class="pub-logo-container">
      <div class="pub-logo-fallback" style="display: flex;">
        <svg class="pub-fallback-icon" width="26" height="26" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round">
          <path d="M4 22h16a2 2 0 0 0 2-2V4a2 2 0 0 0-2-2H8a2 2 0 0 0-2 2v16a2 2 0 0 1-2 2Zm0 0a2 2 0 0 1-2-2v-9c0-1.1.9-2 2-2h2"></path>
          <path d="M18 14h-8"></path>
          <path d="M15 18h-5"></path>
          <path d="M10 6h8v4h-8V6Z"></path>
        </svg>
      </div>
    </div>
  `;
}

function formatPrice(num) {
  if (num === null || num === undefined || isNaN(num) || num <= 0) return 'Custom Inquire';
  const rounded = Math.round(num * 100) / 100;
  if (rounded % 1 === 0) {
    return `$${rounded.toLocaleString('en-US')}`;
  } else {
    return `$${rounded.toLocaleString('en-US', { minimumFractionDigits: 2, maximumFractionDigits: 2 })}`;
  }
}

function stripHtml(str) {
  if (str == null) return '';
  return String(str).replace(/<[^>]*>/g, ' ').replace(/\s+/g, ' ').trim();
}

const FALLBACK_PUBLICATIONS = [
  { name: 'Forbes', url: 'https://forbes.com', domain: 'forbes.com', price: 12420, priceFormatted: '$12,420', da: 94, dr: 94, tat: '1 Week', region: 'United States', sponsored: 'No', dofollow: false, notes: 'Feature', aeo: true, logoUrl: 'https://unavatar.io/forbes.com', fallbackUrl: 'https://t1.gstatic.com/faviconV2?client=SOCIAL&type=FAVICON&fallback_opts=TYPE,SIZE,URL&url=https://forbes.com&size=128' },
  { name: 'Yahoo Finance', url: 'https://finance.yahoo.com', domain: 'yahoo.com', price: 175, priceFormatted: '$175', da: 93, dr: 94, tat: '2-3 Days', region: 'USA', sponsored: 'Yes', dofollow: false, notes: 'Press Release', aeo: true, logoUrl: 'https://unavatar.io/yahoo.com', fallbackUrl: 'https://t1.gstatic.com/faviconV2?client=SOCIAL&type=FAVICON&fallback_opts=TYPE,SIZE,URL&url=https://yahoo.com&size=128' },
  { name: 'Business Insider Africa', url: 'https://africa.businessinsider.com', domain: 'businessinsider.com', price: 920, priceFormatted: '$920', da: 94, dr: 92, tat: '1 Week', region: 'Africa', sponsored: 'No', dofollow: true, notes: 'Feature', aeo: true, logoUrl: 'https://unavatar.io/businessinsider.com', fallbackUrl: 'https://t1.gstatic.com/faviconV2?client=SOCIAL&type=FAVICON&fallback_opts=TYPE,SIZE,URL&url=https://businessinsider.com&size=128' },
  { name: 'Mashable (NL)', url: 'https://nl.mashable.com', domain: 'mashable.com', price: 345, priceFormatted: '$345', da: 93, dr: 91, tat: '2-3 Days', region: 'Netherlands', sponsored: 'No', dofollow: true, notes: 'Feature', aeo: true, logoUrl: 'https://unavatar.io/mashable.com', fallbackUrl: 'https://t1.gstatic.com/faviconV2?client=SOCIAL&type=FAVICON&fallback_opts=TYPE,SIZE,URL&url=https://mashable.com&size=128' },
  { name: 'Entrepreneur (UK)', url: 'https://uk.entrepreneur.com', domain: 'entrepreneur.com', price: 2875, priceFormatted: '$2,875', da: 92, dr: 91, tat: '1 Week', region: 'UK', sponsored: 'No', dofollow: true, notes: 'Feature, Staff-written', aeo: true, logoUrl: 'https://unavatar.io/entrepreneur.com', fallbackUrl: 'https://t1.gstatic.com/faviconV2?client=SOCIAL&type=FAVICON&fallback_opts=TYPE,SIZE,URL&url=https://entrepreneur.com&size=128' },
  { name: 'Reuters', url: 'https://reuters.com', domain: 'reuters.com', price: 1655, priceFormatted: '$1,655', da: 94, dr: 93, tat: '2-3 Days', region: 'United States', sponsored: 'Yes', dofollow: false, notes: 'Press Release', aeo: true, logoUrl: 'https://unavatar.io/reuters.com', fallbackUrl: 'https://t1.gstatic.com/faviconV2?client=SOCIAL&type=FAVICON&fallback_opts=TYPE,SIZE,URL&url=https://reuters.com&size=128' },
  { name: 'USA Today', url: 'https://usatoday.com', domain: 'usatoday.com', price: 135, priceFormatted: '$135', da: 94, dr: 92, tat: '1 Day', region: 'United States', sponsored: 'Yes', dofollow: false, notes: 'Press Release', aeo: true, logoUrl: 'https://unavatar.io/usatoday.com', fallbackUrl: 'https://t1.gstatic.com/faviconV2?client=SOCIAL&type=FAVICON&fallback_opts=TYPE,SIZE,URL&url=https://usatoday.com&size=128' },
  { name: 'Digital Trends', url: 'https://digitaltrends.com', domain: 'digitaltrends.com', price: 3220, priceFormatted: '$3,220', da: 92, dr: 89, tat: '1-2 Weeks', region: 'United States', sponsored: 'No', dofollow: true, notes: 'Feature', aeo: true, logoUrl: 'https://unavatar.io/digitaltrends.com', fallbackUrl: 'https://t1.gstatic.com/faviconV2?client=SOCIAL&type=FAVICON&fallback_opts=TYPE,SIZE,URL&url=https://digitaltrends.com&size=128' },
];

// Global references for testing and backward compatibility
window.PUBLICATIONS_DATA = FALLBACK_PUBLICATIONS;

function initPublicationsExplorer() {
  const pubGrid = document.getElementById('pubGrid');
  const searchInput = document.getElementById('pubSearchInput');
  const searchClear = document.getElementById('pubSearchClear');
  const visibleCountEl = document.getElementById('pubVisibleCount');
  const totalCountEl = document.getElementById('pubTotalCount');
  const sortSelect = document.getElementById('pubSortSelect');
  const loadMoreBtn = document.getElementById('pubLoadMoreBtn');
  const loadMoreContainer = document.getElementById('pubLoadMoreContainer');
  const loadMoreProgress = document.getElementById('pubLoadMoreProgress');
  const favFilterBtn = document.getElementById('btnFavFilter');
  const favCountBadge = document.getElementById('favCount');
  const resetFiltersBtn = document.getElementById('btnResetFilters');
  const activeFiltersBadge = document.getElementById('activeFiltersBadge');

  // Filter dropdown elements
  const filterAeo = document.getElementById('filterAeo');
  const filterDa = document.getElementById('filterDa');
  const filterDr = document.getElementById('filterDr');
  const filterRegion = document.getElementById('filterRegion');
  const filterPrice = document.getElementById('filterPrice');
  const filterTat = document.getElementById('filterTat');
  const filterLinkType = document.getElementById('filterLinkType');
  const filterSponsorship = document.getElementById('filterSponsorship');

  if (!pubGrid) return;

  let allPublications = FALLBACK_PUBLICATIONS.map((p, i) => ({
    ...p,
    id: `pub_fallback_${i}`,
    url: p.url,
    liveByDate: calculateLiveByDate(p.tat),
    logoUrl: p.logoUrl,
    fallbackUrl: p.fallbackUrl || p.faviconUrl,
    faviconUrl: p.fallbackUrl || p.faviconUrl
  }));
  let filteredPublications = [];
  let displayLimit = 24;
  const PAGE_SIZE = 24;
  let onlyFavorites = false;

  // Favorites state
  let favoriteIds = new Set();
  try {
    const saved = localStorage.getItem('digital_prs_fav_pubs');
    if (saved) favoriteIds = new Set(JSON.parse(saved));
  } catch (e) {
    favoriteIds = new Set();
  }

  function updateFavCount() {
    if (favCountBadge) favCountBadge.textContent = favoriteIds.size;
  }
  updateFavCount();

  window.toggleFavorite = function(pubId, event) {
    if (event) {
      event.preventDefault();
      event.stopPropagation();
    }
    if (favoriteIds.has(pubId)) {
      favoriteIds.delete(pubId);
    } else {
      favoriteIds.add(pubId);
    }
    try {
      localStorage.setItem('digital_prs_fav_pubs', JSON.stringify(Array.from(favoriteIds)));
    } catch (e) {}
    updateFavCount();
    
    // Update active button state
    const btn = document.querySelector(`.pub-fav-btn[data-id="${pubId}"]`);
    if (btn) {
      btn.classList.toggle('active', favoriteIds.has(pubId));
      btn.querySelector('svg').setAttribute('fill', favoriteIds.has(pubId) ? '#38c6ec' : 'none');
    }

    if (onlyFavorites) {
      applyFiltersAndRender();
    }
  };

  // CSV Parser supporting RFC 4180 quotes & escaped characters
  function parseCSV(text) {
    const rows = [];
    let row = [''];
    let inQuotes = false;
    for (let i = 0; i < text.length; i++) {
      const c = text[i];
      const next = text[i + 1];
      if (c === '"' && inQuotes && next === '"') {
        row[row.length - 1] += '"';
        i++;
      } else if (c === '"') {
        inQuotes = !inQuotes;
      } else if (c === ',' && !inQuotes) {
        row.push('');
      } else if ((c === '\r' || c === '\n') && !inQuotes) {
        if (c === '\r' && next === '\n') i++;
        rows.push(row);
        row = [''];
      } else {
        row[row.length - 1] += c;
      }
    }
    if (row.length > 1 || (row.length === 1 && row[0] !== '')) rows.push(row);
    return rows;
  }

  // --- Security & Sanitization Utilities ---
  function escapeHtml(str) {
    if (str == null) return '';
    return String(str)
      .replace(/&/g, '&amp;')
      .replace(/</g, '&lt;')
      .replace(/>/g, '&gt;')
      .replace(/"/g, '&quot;')
      .replace(/'/g, '&#39;');
  }

  function sanitizeUrl(urlStr) {
    if (!urlStr || typeof urlStr !== 'string') return '#';
    const trimmed = urlStr.trim();
    if (/^https?:\/\//i.test(trimmed)) {
      return encodeURI(trimmed);
    }
    return '#';
  }

  // Domain extractor
  function extractDomain(urlStr, nameStr) {
    let str = (urlStr || nameStr || '').trim();
    if (!str.startsWith('http://') && !str.startsWith('https://')) {
      str = 'https://' + str;
    }
    try {
      const u = new URL(str);
      return u.hostname.replace(/^www\./, '');
    } catch (e) {
      return (urlStr || '').replace(/^https?:\/\//, '').replace(/^www\./, '').split('/')[0];
    }
  }

  // Name cleaner
  function cleanName(rawName, rawUrl) {
    if (!rawName) return '';
    let name = String(rawName).split(/\r?\n|<br\s*\/?>/i)[0].trim();
    if (name.startsWith('http://') || name.startsWith('https://')) {
      name = extractDomain(name, '').replace(/\.[a-z]+$/, '');
      name = name.charAt(0).toUpperCase() + name.slice(1);
    }
    return name;
  }

  // Dynamic live-by date calculation based on turnaround string
  function calculateLiveByDate(tatStr) {
    const s = (tatStr || '').toLowerCase();
    if (!s || s.includes('request')) return 'Ask us';
    let daysToAdd = 3; // default 3 days
    if (s.includes('1 day') || s.includes('24h') || s.includes('24-48')) {
      daysToAdd = 2;
    } else if (s.includes('3-5') || s.includes('24-72') || s.includes('72h')) {
      daysToAdd = 4;
    } else if (s.includes('1 week') || s.includes('7 day')) {
      daysToAdd = 7;
    } else if (s.includes('1-2 week') || s.includes('2 week')) {
      daysToAdd = 10;
    } else if (s.includes('3-4 week') || s.includes('4-6') || s.includes('month')) {
      daysToAdd = 21;
    }

    const d = new Date();
    d.setDate(d.getDate() + daysToAdd);
    const dayNames = ['Sun', 'Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat'];
    const monthNames = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'];
    return `${dayNames[d.getDay()]} ${d.getDate()} ${monthNames[d.getMonth()]}`;
  }

  // Dynamic row formatter with resilient column mapping and defensive parsing
  function formatRowDynamic(r, index, colMap) {
    const rawNameVal = (colMap.nameIdx >= 0 && r[colMap.nameIdx]) ? r[colMap.nameIdx] : '';
    const rawUrl = (colMap.urlIdx >= 0 && r[colMap.urlIdx]) ? r[colMap.urlIdx] : '';
    
    // Extract name lines (handling embedded notes after newlines or <br>)
    const nameLines = String(rawNameVal).split(/\r?\n|<br\s*\/?>/i).map(s => stripHtml(s).trim()).filter(Boolean);
    const rawMainName = nameLines[0] || '';
    
    if (!rawMainName) {
      return null; // Skip row if name is missing
    }

    const name = stripHtml(cleanName(rawMainName, rawUrl));
    if (!name || name.toLowerCase() === 'website' || name.toLowerCase() === 'publication name' || name.toLowerCase() === 'publication' || name.toLowerCase() === 'name') {
      return null; // Skip header repetitions or empty names
    }

    const domain = extractDomain(rawUrl, name);
    
    // Price validation: Coerce to number, round to 2 decimals, drop rows with price <= 0 or NaN
    const rawPriceStr = (colMap.priceIdx >= 0 && r[colMap.priceIdx]) ? r[colMap.priceIdx] : '';
    const rawPrice = rawPriceStr ? parseFloat(String(rawPriceStr).replace(/[^0-9.]/g, '')) : 0;
    if (isNaN(rawPrice) || rawPrice <= 0) {
      return null; // Drop row if price is 0 or empty
    }
    const price = Math.round(rawPrice * 100) / 100;
    const priceFormatted = formatPrice(price);
    
    // DA & DR validation
    const rawDa = colMap.daIdx >= 0 ? parseInt(r[colMap.daIdx], 10) : 0;
    const da = Math.min(100, Math.max(0, isNaN(rawDa) ? 0 : rawDa));

    const rawDr = colMap.drIdx >= 0 ? parseInt(r[colMap.drIdx], 10) : 0;
    const dr = Math.min(100, Math.max(0, isNaN(rawDr) ? 0 : rawDr));

    // Turnaround Time & Region (defensively strip HTML & whitespace)
    const tat = (colMap.tatIdx >= 0 && r[colMap.tatIdx]) ? stripHtml(r[colMap.tatIdx]).trim().replace(/\s+/g, ' ') : '';
    const region = (colMap.regionIdx >= 0 && r[colMap.regionIdx]) ? stripHtml(r[colMap.regionIdx]).trim().replace(/\s+/g, ' ') : '';
    
    // Sponsorship Normalization: exactly "Yes" | "No" | "Discrete"
    const rawSponsor = (colMap.sponsorIdx >= 0 && r[colMap.sponsorIdx]) ? stripHtml(r[colMap.sponsorIdx]).trim().toLowerCase() : '';
    let sponsored = 'No';
    if (rawSponsor.includes('discrete')) {
      sponsored = 'Discrete';
    } else if (rawSponsor.includes('yes')) {
      sponsored = 'Yes';
    } else {
      sponsored = 'No';
    }
    
    // Do-Follow Normalization: exactly "Yes" | "No"
    const rawDofollow = (colMap.dofollowIdx >= 0 && r[colMap.dofollowIdx]) ? stripHtml(r[colMap.dofollowIdx]).trim().toLowerCase() : '';
    let dofollow = false;
    if (rawDofollow === 'yes' || rawDofollow === 'true' || (rawDofollow.includes('dofollow') && !rawDofollow.includes('nofollow'))) {
      dofollow = true;
    }
    
    // Extract Notes from lines 1..n and explicit notes column if present
    const noteItems = [];
    if (nameLines.length > 1) {
      for (let i = 1; i < nameLines.length; i++) {
        let n = nameLines[i];
        if (/staffon hold/i.test(n)) {
          noteItems.push('Staff');
          noteItems.push('On Hold');
        } else {
          noteItems.push(n);
        }
      }
    }
    if (colMap.notesIdx >= 0 && r[colMap.notesIdx]) {
      const colNote = stripHtml(r[colMap.notesIdx]).trim();
      if (colNote && !noteItems.includes(colNote)) {
        noteItems.push(colNote);
      }
    }
    const notes = noteItems.join(', ');

    // Use the catalogue's own AI-cited flag when it has one; otherwise fall back to authority
    const aeo = (colMap.aiIdx >= 0)
      ? String(r[colMap.aiIdx] || '').trim().toLowerCase() === 'yes'
      : (da >= 80 || dr >= 80 || name.toLowerCase().includes('forbes') || name.toLowerCase().includes('bloomberg') || name.toLowerCase().includes('reuters'));
    const liveByDate = calculateLiveByDate(tat);

    const id = `pub_${index}_${name.toLowerCase().replace(/[^a-z0-9]/g, '_')}`;

    let cleanUrl = rawUrl.trim();
    if (cleanUrl && !cleanUrl.startsWith('http://') && !cleanUrl.startsWith('https://')) {
      cleanUrl = 'https://' + cleanUrl;
    }
    const safeUrl = sanitizeUrl(cleanUrl || (domain ? `https://${domain}` : '#'));

    // Resolve real publication logo & high-res favicon
    const resolvedLogos = resolvePublicationLogo(name, cleanUrl, domain);

    return {
      id,
      name,
      url: safeUrl,
      domain,
      price,
      priceFormatted,
      da,
      dr,
      tat,
      region,
      sponsored,
      dofollow,
      notes,
      aeo,
      liveByDate,
      logoUrl: resolvedLogos.logoUrl,
      fallbackUrl: resolvedLogos.fallbackUrl,
      faviconUrl: resolvedLogos.fallbackUrl
    };
  }

  // Populate dynamic filter options for Region and TAT based on actual dataset values
  function populateDynamicFilterOptions(pubs) {
    if (filterRegion) {
      const currentVal = filterRegion.value;
      const regions = Array.from(new Set(pubs.map(p => p.region).filter(Boolean))).sort((a, b) => a.localeCompare(b));
      filterRegion.innerHTML = `
        <option value="all">All Regions</option>
        ${regions.map(reg => `<option value="${escapeHtml(reg)}">${escapeHtml(reg)}</option>`).join('')}
      `;
      if (currentVal && (currentVal === 'all' || regions.includes(currentVal))) {
        filterRegion.value = currentVal;
      }
    }

    if (filterTat) {
      const currentVal = filterTat.value;
      const tats = Array.from(new Set(pubs.map(p => p.tat).filter(Boolean))).sort((a, b) => a.localeCompare(b));
      filterTat.innerHTML = `
        <option value="all">All Turnaround Times</option>
        ${tats.map(t => `<option value="${escapeHtml(t)}">${escapeHtml(t)}</option>`).join('')}
      `;
      if (currentVal && (currentVal === 'all' || tats.includes(currentVal))) {
        filterTat.value = currentVal;
      }
    }
  }

  // Fetch with single retry
  async function fetchWithRetry(url, retries = 1) {
    for (let attempt = 0; attempt <= retries; attempt++) {
      try {
        const res = await fetch(url);
        if (res.ok) {
          const text = await res.text();
          if (text && text.length > 50) return text;
        }
      } catch (err) {
        if (attempt === retries) throw err;
        await new Promise(r => setTimeout(r, 600));
      }
    }
    throw new Error('Publications data fetch failed after retry');
  }

  // Fetch publications data with 5-minute caching & dynamic column mapping
  async function loadPublicationsData() {
    let rawCsv = '';

    // 1. Check localStorage cache
    try {
      const cached = localStorage.getItem(CACHE_KEY_DATA);
      const cachedTime = localStorage.getItem(CACHE_KEY_TIME);
      if (cached && cachedTime && (Date.now() - parseInt(cachedTime, 10)) < CACHE_TTL_MS) {
        rawCsv = cached;
      }
    } catch (e) {}

    // 2. If not in cache, fetch live from published URL with retry
    if (!rawCsv) {
      try {
        rawCsv = await fetchWithRetry(GOOGLE_SHEET_CSV_URL, 1);
        try {
          localStorage.setItem(CACHE_KEY_DATA, rawCsv);
          localStorage.setItem(CACHE_KEY_TIME, Date.now().toString());
        } catch (e) {}
      } catch (err) {
        // Fallback to cached even if expired
        try {
          const expiredCached = localStorage.getItem(CACHE_KEY_DATA);
          if (expiredCached) rawCsv = expiredCached;
        } catch (e) {}
      }
    }

    // 3. Process CSV with dynamic column header resolution
    if (rawCsv) {
      const rows = parseCSV(rawCsv);
      if (rows && rows.length > 1) {
        const headerRow = rows[0].map(h => (h || '').trim().toLowerCase());
        
        // Find column indices based on header names
        let nameIdx = headerRow.findIndex(h => h.includes('name') || h.includes('publication') || h.includes('outlet'));
        if (nameIdx === -1) nameIdx = headerRow.findIndex(h => h.includes('website'));
        let urlIdx = headerRow.findIndex((h, idx) => idx !== nameIdx && (h === 'url' || h.includes('link') || h.includes('website') || h.includes('domain')));
        let priceIdx = headerRow.findIndex(h => h.includes('price') || h.includes('cost') || h.includes('fee') || h.includes('rate'));
        let daIdx = headerRow.findIndex(h => h === 'da' || h.includes('domain auth'));
        let drIdx = headerRow.findIndex(h => h === 'dr' || h.includes('domain rat'));
        let tatIdx = headerRow.findIndex(h => h.includes('tat') || h.includes('turnaround') || h.includes('time') || h.includes('speed'));
        let regionIdx = headerRow.findIndex(h => h.includes('region') || h.includes('country') || h.includes('geo') || h.includes('location'));
        let sponsorIdx = headerRow.findIndex(h => h.includes('sponsor') || h.includes('type') || h.includes('editorial'));
        let dofollowIdx = headerRow.findIndex(h => h.includes('follow') || h.includes('link type') || h.includes('dofollow'));
        let notesIdx = headerRow.findIndex(h => h.includes('note') || h.includes('comment') || h.includes('detail') || h.includes('extra'));
        const aiIdx = headerRow.findIndex(h => h === 'ai' || h.includes('ai cited') || h === 'llm');

        // Resilient defaults for new schema: Name(0), URL(1), Price(2), DA(3), DR(4), TAT(5), Region(6), Sponsored(7), DoFollow(8), Notes(9)
        if (nameIdx === -1) nameIdx = 0;
        if (urlIdx === -1) urlIdx = 1;
        if (priceIdx === -1) priceIdx = 2;
        if (daIdx === -1) daIdx = 3;
        if (drIdx === -1) drIdx = 4;
        if (tatIdx === -1) tatIdx = 5;
        if (regionIdx === -1) regionIdx = 6;
        if (sponsorIdx === -1) sponsorIdx = 7;
        if (dofollowIdx === -1) dofollowIdx = 8;
        if (notesIdx === -1) notesIdx = 9;

        const colMap = { nameIdx, urlIdx, priceIdx, daIdx, drIdx, tatIdx, regionIdx, sponsorIdx, dofollowIdx, notesIdx, aiIdx };

        // Transform rows
        allPublications = [];
        for (let i = 1; i < rows.length; i++) {
          const row = rows[i];
          if (!row || row.length === 0) continue;
          const pub = formatRowDynamic(row, i, colMap);
          if (pub && pub.name) {
            allPublications.push(pub);
          }
        }
      }
    }

    // Safety fallback if CSV was empty or parse issue
    if (!allPublications || allPublications.length === 0) {
      allPublications = FALLBACK_PUBLICATIONS.map((p, i) => ({
        ...p,
        id: `pub_fallback_${i}`,
        url: p.url,
        liveByDate: calculateLiveByDate(p.tat),
        logoUrl: p.logoUrl,
        fallbackUrl: p.fallbackUrl || p.faviconUrl,
        faviconUrl: p.fallbackUrl || p.faviconUrl
      }));
    }

    // Populate global reference
    window.PUBLICATIONS_DATA = allPublications;

    // Populate dynamic filter options
    populateDynamicFilterOptions(allPublications);

    // Apply initial filters & render
    applyFiltersAndRender();
  }

  // Card HTML template adhering to strict color, logo container, and typography hierarchy
  function renderCard(pub) {
    const isFav = favoriteIds.has(pub.id);
    let displayType = pub.sponsored === 'No' ? 'Editorial Article' : (pub.sponsored === 'Discrete' ? 'Discrete Placement' : 'Press Release');

    const safeName = escapeHtml(pub.name);
    const safeId = escapeHtml(pub.id);
    const safeRegion = escapeHtml(pub.region);
    const safeTat = escapeHtml(pub.tat);
    const safePrice = escapeHtml(pub.priceFormatted);
    const safeLiveBy = escapeHtml(pub.liveByDate);
    const safeUrl = sanitizeUrl(pub.url);

    // Notes pill badges
    const rawNotes = (pub.notes || '');
    const notesList = rawNotes.split(/,\s*|;\s*/).map(n => n.trim()).filter(Boolean);
    const notesBadges = notesList.map(note => {
      const isAmber = note.toLowerCase().includes('on hold');
      const safeNote = escapeHtml(note);
      return `<span class="tag-pill ${isAmber ? 'tag-note-on-hold' : 'tag-note'}">${isAmber ? '⚠ ' : ''}${safeNote}</span>`;
    }).join('');

    // DA / DR stats row (hide gracefully if missing or 0)
    const hasDa = pub.da > 0;
    const hasDr = pub.dr > 0;
    let statsRowHtml = '';
    if (hasDa || hasDr) {
      statsRowHtml = `
        <div class="pub-stats-row">
          ${hasDa ? `<span class="pub-stat-badge">DA <strong>${pub.da}</strong></span>` : ''}
          ${hasDa && hasDr ? `<span class="pub-stat-divider">|</span>` : ''}
          ${hasDr ? `<span class="pub-stat-badge">DR <strong>${pub.dr}</strong></span>` : ''}
          ${safeRegion ? `<span class="pub-stat-divider">|</span><span class="pub-stat-badge pub-stat-region" title="${safeRegion}">${safeRegion}</span>` : ''}
        </div>
      `;
    } else if (safeRegion) {
      statsRowHtml = `
        <div class="pub-stats-row">
          <span class="pub-stat-badge pub-stat-region" title="${safeRegion}">${safeRegion}</span>
        </div>
      `;
    }

    return `
      <div class="pub-card-v2" data-id="${safeId}">
        <!-- Header Media Area -->
        <div class="pub-card-media">
          <button class="pub-fav-btn ${isFav ? 'active' : ''}" data-id="${safeId}"  aria-label="Save to favorites">
            <svg width="15" height="15" viewBox="0 0 24 24" fill="${isFav ? '#38c6ec' : 'none'}" stroke="currentColor" stroke-width="2"><path d="M20.84 4.61a5.5 5.5 0 0 0-7.78 0L12 5.67l-1.06-1.06a5.5 5.5 0 0 0-7.78 7.78l1.06 1.06L12 21.23l7.78-7.78 1.06-1.06a5.5 5.5 0 0 0 0-7.78z"></path></svg>
          </button>
          
          <span class="pub-type-badge">${displayType}</span>

          ${renderPublicationLogo(pub)}
        </div>

        <!-- Name, Stats & Tags (Equal Height Body) -->
        <div class="pub-card-body">
          <h3 class="pub-card-name" title="${safeName}">${safeName}</h3>
          
          ${statsRowHtml}

          <!-- Tag Pills (Fixed Vertical Stack) -->
          <div class="pub-tags-grid">
            ${pub.sponsored === 'Discrete' ? '<span class="tag-pill tag-discrete">Sponsored: Discrete</span>' : ''}
            <span class="tag-pill ${pub.dofollow ? 'tag-link-dofollow' : 'tag-link-nofollow'}">
              ${pub.dofollow ? '✓ Dofollow Link' : 'Nofollow Link'}
            </span>
            ${safeTat ? `<span class="tag-pill tag-tat">⏱ ${safeTat}</span>` : ''}
            ${notesBadges}
            <span class="tag-pill tag-indexed">✓ Google Indexed</span>
            ${pub.aeo ? '<span class="tag-pill tag-aeo">★ AI / LLM Cited</span>' : ''}
          </div>

          <!-- View Example Link -->
          ${safeUrl && safeUrl !== '#' ? `
            <a href="${safeUrl}" target="_blank" rel="noopener noreferrer" class="pub-example-link">
              <span>View example live</span>
              <svg width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5"><line x1="7" y1="17" x2="17" y2="7"></line><polyline points="7 7 17 7 17 17"></polyline></svg>
            </a>
          ` : ''}
        </div>

        <!-- Pricing & Guarantee Footer -->
        <div class="pub-card-footer">
          <div class="pub-price-large">${safePrice}</div>
          
          <div class="pub-live-info">
            <div class="pub-live-date">
              <svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="#10B981" stroke-width="2.5"><circle cx="12" cy="12" r="10"></circle><polyline points="12 6 12 12 16 14"></polyline></svg>
              <span>Live by ${safeLiveBy}</span>
            </div>
            <div class="pub-refund-guarantee">Not published? Full refund.</div>
          </div>

          <button class="pub-get-featured-btn" data-outlet="${safeName}" aria-label="Get featured on ${safeName}">
            <span>Get Featured</span>
            <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5"><line x1="5" y1="12" x2="19" y2="12"></line><polyline points="12 5 19 12 12 19"></polyline></svg>
          </button>
        </div>
      </div>
    `;
  }

  // Filter & Sort Engine
  function applyFiltersAndRender() {
    const searchVal = (searchInput ? searchInput.value : '').trim().toLowerCase();
    const aeoVal = filterAeo ? filterAeo.value : 'all';
    const daVal = filterDa ? filterDa.value : 'all';
    const drVal = filterDr ? filterDr.value : 'all';
    const regionVal = filterRegion ? filterRegion.value : 'all';
    const priceVal = filterPrice ? filterPrice.value : 'all';
    const tatVal = filterTat ? filterTat.value : 'all';
    const linkVal = filterLinkType ? filterLinkType.value : 'all';
    const sponsorVal = filterSponsorship ? filterSponsorship.value : 'all';
    const sortVal = sortSelect ? sortSelect.value : 'da-desc';

    // Show / hide search clear button
    if (searchClear) {
      searchClear.classList.toggle('visible', searchVal.length > 0);
    }

    // Check active filters count
    let activeFiltersCount = 0;
    if (searchVal) activeFiltersCount++;
    if (aeoVal !== 'all') activeFiltersCount++;
    if (daVal !== 'all') activeFiltersCount++;
    if (drVal !== 'all') activeFiltersCount++;
    if (regionVal !== 'all') activeFiltersCount++;
    if (priceVal !== 'all') activeFiltersCount++;
    if (tatVal !== 'all') activeFiltersCount++;
    if (linkVal !== 'all') activeFiltersCount++;
    if (sponsorVal !== 'all') activeFiltersCount++;
    if (onlyFavorites) activeFiltersCount++;

    if (activeFiltersBadge) {
      if (activeFiltersCount > 0) {
        activeFiltersBadge.style.display = 'inline-block';
        activeFiltersBadge.textContent = `${activeFiltersCount} Active`;
      } else {
        activeFiltersBadge.style.display = 'none';
      }
    }

    // Filter array
    filteredPublications = allPublications.filter(pub => {
      // Favorites toggle
      if (onlyFavorites && !favoriteIds.has(pub.id)) {
        return false;
      }

      // Search
      if (searchVal) {
        const matchName = pub.name.toLowerCase().includes(searchVal);
        const matchDomain = pub.domain.toLowerCase().includes(searchVal);
        const matchRegion = pub.region.toLowerCase().includes(searchVal);
        const matchNotes = (pub.notes || '').toLowerCase().includes(searchVal);
        if (!matchName && !matchDomain && !matchRegion && !matchNotes) return false;
      }

      // 1. AEO
      if (aeoVal === 'ai-cited' && !pub.aeo) return false;
      if (aeoVal === 'standard' && pub.aeo) return false;

      // 2. DA
      if (daVal === '90' && pub.da < 90) return false;
      if (daVal === '80' && pub.da < 80) return false;
      if (daVal === '70' && pub.da < 70) return false;
      if (daVal === '50' && pub.da < 50) return false;
      if (daVal === 'under50' && pub.da >= 50) return false;

      // 3. DR
      if (drVal === '90' && pub.dr < 90) return false;
      if (drVal === '80' && pub.dr < 80) return false;
      if (drVal === '70' && pub.dr < 70) return false;
      if (drVal === '50' && pub.dr < 50) return false;

      // 4. Region
      if (regionVal !== 'all') {
        const regLower = pub.region.toLowerCase();
        const targetLower = regionVal.toLowerCase();
        if (pub.region !== regionVal && !regLower.includes(targetLower)) return false;
      }

      // 5. Pricing
      if (priceVal === 'under100' && (pub.price <= 0 || pub.price >= 100)) return false;
      if (priceVal === '100-500' && (pub.price < 100 || pub.price > 500)) return false;
      if (priceVal === '500-1500' && (pub.price < 500 || pub.price > 1500)) return false;
      if (priceVal === '1500-3000' && (pub.price < 1500 || pub.price > 3000)) return false;
      if (priceVal === '3000+' && pub.price < 3000) return false;

      // 6. Turnaround Time
      if (tatVal !== 'all') {
        if (tatVal === 'fast') {
          const t = pub.tat.toLowerCase();
          if (!t.includes('1 day') && !t.includes('24-72') && !t.includes('3-5') && !t.includes('24h') && !t.includes('48h')) return false;
        } else if (tatVal === '1week') {
          const t = pub.tat.toLowerCase();
          if (!t.includes('1 week') && !t.includes('7 day')) return false;
        } else if (tatVal === '2weeks') {
          const t = pub.tat.toLowerCase();
          if (!t.includes('1-2 week') && !t.includes('2 week')) return false;
        } else if (tatVal === 'slow') {
          const t = pub.tat.toLowerCase();
          if (!t.includes('3-4') && !t.includes('4-6') && !t.includes('month') && !t.includes('3 week')) return false;
        } else {
          if (pub.tat !== tatVal && !pub.tat.toLowerCase().includes(tatVal.toLowerCase())) return false;
        }
      }

      // 7. Link Type
      if ((linkVal === 'yes' || linkVal === 'dofollow') && !pub.dofollow) return false;
      if ((linkVal === 'no' || linkVal === 'nofollow') && pub.dofollow) return false;

      // 8. Sponsorship
      if (sponsorVal === 'no' && pub.sponsored.toLowerCase() !== 'no') return false;
      if (sponsorVal === 'discrete' && pub.sponsored.toLowerCase() !== 'discrete') return false;
      if (sponsorVal === 'yes' && pub.sponsored.toLowerCase() !== 'yes') return false;

      return true;
    });

    // Sorting
    filteredPublications.sort((a, b) => {
      if (sortVal === 'da-desc') return (b.da || 0) - (a.da || 0) || (b.dr || 0) - (a.dr || 0) || (a.price || 0) - (b.price || 0);
      if (sortVal === 'dr-desc') return (b.dr || 0) - (a.dr || 0) || (b.da || 0) - (a.da || 0);
      if (sortVal === 'price-asc') return (a.price || 999999) - (b.price || 999999);
      if (sortVal === 'price-desc') return (b.price || 0) - (a.price || 0);
      if (sortVal === 'name-asc') return a.name.localeCompare(b.name);
      return (b.da || 0) - (a.da || 0);
    });

    renderGrid();
  }

  function renderGrid() {
    const total = filteredPublications.length;
    const visibleItems = filteredPublications.slice(0, displayLimit);

    // Update counters
    if (visibleCountEl) visibleCountEl.textContent = Math.min(displayLimit, total).toLocaleString();
    // Headline count = distinct publication websites (hostnames) rounded down to the hundred (2,203 -> 2,200+), same figure as the rest of the site
    const pubCountLabel = Math.floor(new Set(allPublications.map(p => String(p.url || p.name).trim().toLowerCase().replace(/^https?:\/\//, '').replace(/^www\./, '').split('/')[0])).size / 100) * 100;
    if (totalCountEl) totalCountEl.textContent = pubCountLabel.toLocaleString() + '+';

    if (total === 0) {
      pubGrid.innerHTML = `
        <div role="status" aria-live="polite" style="grid-column: 1/-1; text-align: center; padding: 60px 20px; background: var(--bg-surface); border: 1px dashed var(--border-color); border-radius: 16px;">
          <div style="font-size: 36px; margin-bottom: 12px; color: var(--color-accent);">✦</div>
          <h4 style="font-size: 18px; color: var(--color-ink); margin-bottom: 8px;">No publications match your filter criteria</h4>
          <p style="font-size: 14px; color: var(--color-muted); max-width: 480px; margin: 0 auto 20px;">
            Nothing matches those filters. Try clearing or widening them, or ask us about a publication that is not listed.
          </p>
          <button class="pub-reset-btn" style="border-style: solid; padding: 10px 24px; border-color: var(--color-accent); color: #024869; background: #e8f9fd; touch-action: manipulation; cursor: pointer;" data-action="reset-filters">
            Reset All Filters
          </button>
        </div>
      `;
      if (loadMoreContainer) loadMoreContainer.style.display = 'none';
      return;
    }

    pubGrid.innerHTML = visibleItems.map(pub => renderCard(pub)).join('');

    // Load More visibility
    if (loadMoreContainer) {
      if (displayLimit < total) {
        loadMoreContainer.style.display = 'flex';
        if (loadMoreProgress) {
          loadMoreProgress.textContent = total === allPublications.length
            ? `Showing ${Math.min(displayLimit, total).toLocaleString()} of ${pubCountLabel.toLocaleString()}+ publications`
            : `Showing ${Math.min(displayLimit, total).toLocaleString()} of ${total.toLocaleString()} filtered listings (${pubCountLabel.toLocaleString()}+ publications in the catalogue)`;
        }
      } else {
        loadMoreContainer.style.display = 'none';
      }
    }
  }

  // Event Listeners for Filters
  if (searchInput) {
    searchInput.addEventListener('input', () => {
      displayLimit = PAGE_SIZE;
      applyFiltersAndRender();
    });
  }

  if (searchClear) {
    searchClear.addEventListener('click', () => {
      searchInput.value = '';
      displayLimit = PAGE_SIZE;
      applyFiltersAndRender();
    });
  }

  // Dropdown filter change listeners
  [filterAeo, filterDa, filterDr, filterRegion, filterPrice, filterTat, filterLinkType, filterSponsorship, sortSelect].forEach(el => {
    if (el) {
      el.addEventListener('change', () => {
        displayLimit = PAGE_SIZE;
        applyFiltersAndRender();
      });
    }
  });

  if (favFilterBtn) {
    favFilterBtn.addEventListener('click', () => {
      onlyFavorites = !onlyFavorites;
      favFilterBtn.classList.toggle('active', onlyFavorites);
      displayLimit = PAGE_SIZE;
      applyFiltersAndRender();
    });
  }

  if (resetFiltersBtn) {
    resetFiltersBtn.addEventListener('click', () => {
      if (searchInput) searchInput.value = '';
      if (filterAeo) filterAeo.value = 'all';
      if (filterDa) filterDa.value = 'all';
      if (filterDr) filterDr.value = 'all';
      if (filterRegion) filterRegion.value = 'all';
      if (filterPrice) filterPrice.value = 'all';
      if (filterTat) filterTat.value = 'all';
      if (filterLinkType) filterLinkType.value = 'all';
      if (filterSponsorship) filterSponsorship.value = 'all';
      if (sortSelect) sortSelect.value = 'da-desc';
      onlyFavorites = false;
      if (favFilterBtn) favFilterBtn.classList.remove('active');
      displayLimit = PAGE_SIZE;
      applyFiltersAndRender();
    });
  }

  if (loadMoreBtn) {
    loadMoreBtn.addEventListener('click', () => {
      displayLimit += PAGE_SIZE;
      renderGrid();
    });
  }

  // Event delegation for Get Featured CTA buttons
  if (pubGrid) {
    pubGrid.addEventListener('click', (e) => {
      const btn = e.target.closest('.pub-get-featured-btn');
      if (btn && btn.dataset.outlet) {
        openBookingModalWithOutlet(btn.dataset.outlet);
      }
    });
  }

  // External goal filtering hook
  // Goal cards: each one applies the filter its card describes
  window.filterByGoal = function(goal, searchTerm) {
    if (goal === 'removal' || goal === 'print') {
      const opener = document.querySelector('[data-open-modal]');
      const outlet = document.getElementById('modalOutletInput');
      if (opener) opener.click();
      if (outlet) outlet.value = goal === 'print' ? 'Print magazine (title / page, spread or cover)' : 'Removal: link to the article or review';
      return;
    }

    const pubSection = document.getElementById('publications');
    if (pubSection) pubSection.scrollIntoView({ behavior: 'smooth' });

    if (resetFiltersBtn) resetFiltersBtn.click();

    if (goal === 'big' && filterDa) filterDa.value = '90';
    else if (goal === 'dofollow' && filterLinkType) filterLinkType.value = 'yes';
    else if (goal === 'ai' && filterAeo) filterAeo.value = 'ai-cited';
    else if (goal === 'editorial' && filterSponsorship) filterSponsorship.value = 'no';
    if (searchTerm && searchInput) searchInput.value = searchTerm;

    displayLimit = PAGE_SIZE;
    applyFiltersAndRender();
  };

  // Immediate pre-render with initial catalog (eliminates 0-of-0)
  applyFiltersAndRender();

  // Start data loading from the local catalogue
  loadPublicationsData();
}



/* ==========================================================================
   3. PR ROI & Earned Media Value (EMV) Calculator
   ========================================================================== */
function initRoiCalculator() {
  const articlesSlider = document.getElementById('calcArticlesSlider');
  const articlesVal = document.getElementById('calcArticlesVal');
  const tierSelect = document.getElementById('calcTierSelect');
  const emvTotal = document.getElementById('calcEmvTotal');
  const impressionsEst = document.getElementById('calcImpressionsEst');
  const adEquivEst = document.getElementById('calcAdEquivEst');
  const costSavingsEst = document.getElementById('calcCostSavingsEst');

  if (!articlesSlider || !emvTotal) return;

  function recalculate() {
    const articles = parseInt(articlesSlider.value, 10);
    const tierMultiplier = parseFloat(tierSelect.value);

    // Dynamic calculations
    const baseValuePerArticle = 14500 * tierMultiplier;
    const totalEmv = articles * baseValuePerArticle;
    const estImpressions = (articles * 85000 * tierMultiplier);
    const adEquiv = Math.round(totalEmv * 0.88);
    const traditionalPrAgencyCost = articles * 5500;
    const digitalPrsCost = articles * 1250;
    const estimatedSavings = Math.max(0, traditionalPrAgencyCost - digitalPrsCost);

    articlesVal.textContent = `${articles} Article${articles > 1 ? 's' : ''}`;
    emvTotal.textContent = `$${totalEmv.toLocaleString()}`;
    impressionsEst.textContent = `${(estImpressions / 1000).toFixed(0)}K+ Targeted Views`;
    adEquivEst.textContent = `$${adEquiv.toLocaleString()}`;
    costSavingsEst.textContent = `$${estimatedSavings.toLocaleString()} vs Old Retainers`;
  }

  articlesSlider.addEventListener('input', recalculate);
  tierSelect.addEventListener('change', recalculate);

  recalculate();
}

/* ==========================================================================
   4. Pricing Switcher (One-Off vs. Monthly Retainer)
   ========================================================================== */
function initPricingToggle() {
  const toggleBtn = document.getElementById('pricingToggle');
  const labelOneOff = document.getElementById('labelOneOff');
  const labelMonthly = document.getElementById('labelMonthly');
  const priceSingle = document.getElementById('priceSingle');
  const priceRankings = document.getElementById('priceRankings');
  const priceLogos = document.getElementById('priceLogos');
  const cadenceSingle = document.getElementById('cadenceSingle');
  const cadenceRankings = document.getElementById('cadenceRankings');
  const cadenceLogos = document.getElementById('cadenceLogos');

  if (!toggleBtn) return;

  let isMonthly = true;

  function updatePricing() {
    if (isMonthly) {
      toggleBtn.classList.add('monthly');
      labelMonthly.classList.add('active');
      labelOneOff.classList.remove('active');

      if (priceSingle) priceSingle.textContent = '175';
      if (priceRankings) priceRankings.textContent = '920';
      if (priceLogos) priceLogos.textContent = '12,420';

      if (cadenceSingle) cadenceSingle.textContent = '/ Yahoo Finance release';
      if (cadenceRankings) cadenceRankings.textContent = '/ Business Insider Africa feature';
      if (cadenceLogos) cadenceLogos.textContent = '/ Forbes feature';
    } else {
      toggleBtn.classList.remove('monthly');
      labelOneOff.classList.add('active');
      labelMonthly.classList.remove('active');

      if (priceSingle) priceSingle.textContent = '65';
      if (priceRankings) priceRankings.textContent = '345';
      if (priceLogos) priceLogos.textContent = '2,875';

      if (cadenceSingle) cadenceSingle.textContent = '/ entry press release';
      if (cadenceRankings) cadenceRankings.textContent = '/ Mashable (NL) feature';
      if (cadenceLogos) cadenceLogos.textContent = '/ Entrepreneur UK feature';
    }
  }

  toggleBtn.addEventListener('click', () => {
    isMonthly = !isMonthly;
    updatePricing();
  });

  if (labelOneOff) labelOneOff.addEventListener('click', () => { isMonthly = false; updatePricing(); });
  if (labelMonthly) labelMonthly.addEventListener('click', () => { isMonthly = true; updatePricing(); });
}

/* ==========================================================================
   5. Interactive FAQ Accordion
   ========================================================================== */
function initFaqAccordion() {
  const faqItems = document.querySelectorAll('.faq-item');

  faqItems.forEach(item => {
    const questionBtn = item.querySelector('.faq-question');
    if (questionBtn) {
      questionBtn.addEventListener('click', () => {
        const isActive = item.classList.contains('active');
        faqItems.forEach(i => i.classList.remove('active'));
        if (!isActive) {
          item.classList.add('active');
        }
      });
    }
  });
}

/* ==========================================================================
   6. Consultation & Booking Multi-Step Modal
   ========================================================================== */
let selectedOutletFromDirectory = '';

window.openBookingModalWithOutlet = function(outletName) {
  selectedOutletFromDirectory = outletName;
  const modal = document.getElementById('consultationModal');
  if (modal) {
    modal.classList.add('open');
    document.body.style.overflow = 'hidden';
    const outletInput = document.getElementById('modalOutletInput');
    if (outletInput && outletName) {
      outletInput.value = outletName;
    }
  }
};

function initConsultationModal() {
  const modal = document.getElementById('consultationModal');
  const openButtons = document.querySelectorAll('[data-open-modal]');
  const closeBtn = document.getElementById('modalCloseBtn');
  const stepDots = document.querySelectorAll('.step-dot');
  const steps = document.querySelectorAll('.form-step');
  const nextBtn = document.getElementById('modalNextBtn');
  const prevBtn = document.getElementById('modalPrevBtn');
  const submitBtn = document.getElementById('modalSubmitBtn');
  const goalChips = document.querySelectorAll('.goal-chip');
  const selectedGoalInput = document.getElementById('modalGoalInput');

  if (!modal) return;

  let currentStep = 1;

  function showStep(stepNum) {
    currentStep = stepNum;
    steps.forEach((s, idx) => {
      s.classList.toggle('active', idx + 1 === stepNum);
    });
    stepDots.forEach((dot, idx) => {
      dot.classList.toggle('active', idx < stepNum);
    });

    if (prevBtn) {
      prevBtn.style.display = stepNum === 1 ? 'none' : 'inline-flex';
    }
    if (nextBtn) {
      nextBtn.style.display = stepNum === 3 ? 'none' : 'inline-flex';
    }
    if (submitBtn) {
      submitBtn.style.display = stepNum === 3 ? 'inline-flex' : 'none';
    }
  }

  openButtons.forEach(btn => {
    btn.addEventListener('click', (e) => {
      e.preventDefault();
      modal.classList.add('open');
      document.body.style.overflow = 'hidden';
      showStep(1);
    });
  });

  function closeModal() {
    modal.classList.remove('open');
    document.body.style.overflow = '';
  }

  if (closeBtn) closeBtn.addEventListener('click', closeModal);
  modal.addEventListener('click', (e) => {
    if (e.target === modal) closeModal();
  });
  document.addEventListener('keydown', (e) => {
    if (e.key === 'Escape' && modal.classList.contains('open')) {
      closeModal();
    }
  });

  // Goal chips selection
  goalChips.forEach(chip => {
    chip.addEventListener('click', () => {
      goalChips.forEach(c => c.classList.remove('selected'));
      chip.classList.add('selected');
      if (selectedGoalInput) {
        selectedGoalInput.value = chip.getAttribute('data-goal') || chip.textContent.trim();
      }
    });
  });

  // Step navigation
  if (nextBtn) {
    nextBtn.addEventListener('click', () => {
      if (currentStep < 3) {
        showStep(currentStep + 1);
      }
    });
  }

  if (prevBtn) {
    prevBtn.addEventListener('click', () => {
      if (currentStep > 1) {
        showStep(currentStep - 1);
      }
    });
  }

  // Form submission simulation
  const consultationForm = document.getElementById('consultationForm');
  if (consultationForm) {
    consultationForm.addEventListener('submit', (e) => {
      e.preventDefault();
      const modalBody = modal.querySelector('.modal-body');
      const modalFooter = modal.querySelector('.modal-footer');
      const modalStepIndicator = modal.querySelector('.modal-step-indicator');

      const rawNameVal = document.getElementById('modalNameInput')?.value || 'Valued Executive';
      const safeNameVal = String(rawNameVal)
        .replace(/&/g, '&amp;')
        .replace(/</g, '&lt;')
        .replace(/>/g, '&gt;')
        .replace(/"/g, '&quot;')
        .replace(/'/g, '&#39;');
      const emailVal = document.getElementById('modalEmailInput')?.value || '';
      const honeypot = document.getElementById('modalHoneypotInput')?.value;
      const refCode = 'BB-' + Math.floor(100000 + Math.random() * 900000);

      if (honeypot) {
        return;
      }
      
      if (!emailVal || !emailVal.includes('@') || !emailVal.includes('.')) {
        alert('Please provide a valid corporate/executive email address.');
        return;
      }

      // No server behind this form: hand the enquiry to WhatsApp (or email) so it actually reaches the team.
      const val = (id) => (document.getElementById(id)?.value || '').trim();
      const lines = [
        'New placement enquiry (' + refCode + ')',
        'Goal: ' + val('modalGoalInput'),
        'Publications: ' + (val('modalOutletInput') || '-'),
        'Timeline: ' + (val('modalTimelineSelect') || '-'),
        'Name: ' + val('modalNameInput'),
        'Email: ' + emailVal,
        'Company/website: ' + (val('modalCompanyInput') || '-'),
        'Phone: ' + (val('modalPhoneInput') || '-')
      ];
      const msg = encodeURIComponent(lines.join('\n'));
      const waUrl = 'https://wa.me/447311127725?text=' + msg;
      const mailUrl = 'mailto:grokxseo@gmail.com?subject=' + encodeURIComponent('Placement enquiry ' + refCode) + '&body=' + msg;
      window.open(waUrl, '_blank', 'noopener');

      if (modalStepIndicator) modalStepIndicator.style.display = 'none';
      if (modalFooter) modalFooter.style.display = 'none';

      modalBody.innerHTML = `
        <div class="modal-success-state" role="status" aria-live="polite">
          <div class="success-icon-badge">
            <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5">
              <path d="M22 11.08V12a10 10 0 1 1-5.93-9.14"></path>
              <polyline points="22 4 12 14.01 9 11.01"></polyline>
            </svg>
          </div>
          <h4>One last step: press send</h4>
          <p>Thank you, <strong>${safeNameVal}</strong>. We opened WhatsApp with your details filled in. Press send there and a member of the GrokXSEO team will reply with prices and dates.</p>
          <div style="background: rgba(56,198,236,0.1); border: 1px dashed var(--color-accent); border-radius: 8px; padding: 14px; margin: 20px 0; font-family: monospace; font-size: 14px; color: #024869;">
            Your reference: <strong>${refCode}</strong>
          </div>
          <p style="font-size: 13px; color: var(--color-muted);">WhatsApp didn't open? <a href="${waUrl}" target="_blank" rel="noopener">Open WhatsApp</a> or <a href="${mailUrl}">send it by email</a> instead.</p>
          <button class="btn btn-gold" style="margin-top: 24px;" data-action="close-consultation">Done</button>
        </div>
      `;
    });
  }
}

/* ==========================================================================
   7. Viewport Stats Number Counter
   ========================================================================== */
function initStatsCounter() {
  const statNumbers = document.querySelectorAll('.stat-number');
  let hasAnimated = false;

  const observer = new IntersectionObserver((entries) => {
    entries.forEach(entry => {
      if (entry.isIntersecting && !hasAnimated) {
        hasAnimated = true;
        statNumbers.forEach(stat => {
          const target = parseInt(stat.getAttribute('data-count'), 10);
          const suffix = stat.getAttribute('data-suffix') || '';
          if (isNaN(target)) return;

          let count = 0;
          const duration = 1800;
          const stepTime = 25;
          const totalSteps = duration / stepTime;
          const increment = target / totalSteps;

          const timer = setInterval(() => {
            count += increment;
            if (count >= target) {
              count = target;
              clearInterval(timer);
            }
            stat.textContent = Math.floor(count).toLocaleString() + suffix;
          }, stepTime);
        });
      }
    });
  }, { threshold: 0.3 });

  const statsSection = document.querySelector('.stats-section');
  if (statsSection) {
    observer.observe(statsSection);
  }
}

/* ==========================================================================
   8. Live Global Office Clocks (NY, London, Sydney)
   ========================================================================== */
function initWorldClocks() {
  const clockNY = document.getElementById('clockNY');
  const clockLondon = document.getElementById('clockLondon');
  const clockSydney = document.getElementById('clockSydney');

  function updateClocks() {
    const now = new Date();

    const optionsNY = { timeZone: 'America/New_York', hour: '2-digit', minute: '2-digit', second: '2-digit', hour12: false };
    const optionsLondon = { timeZone: 'Europe/London', hour: '2-digit', minute: '2-digit', second: '2-digit', hour12: false };
    const optionsSydney = { timeZone: 'Australia/Sydney', hour: '2-digit', minute: '2-digit', second: '2-digit', hour12: false };

    if (clockNY) clockNY.textContent = new Intl.DateTimeFormat('en-US', optionsNY).format(now);
    if (clockLondon) clockLondon.textContent = new Intl.DateTimeFormat('en-GB', optionsLondon).format(now);
    if (clockSydney) clockSydney.textContent = new Intl.DateTimeFormat('en-AU', optionsSydney).format(now);
  }

  updateClocks();
  setInterval(updateClocks, 1000);
}

/* ==========================================================================
   9. Three.js 3D Golden Particle & Wave Shader Background
   ========================================================================== */
function initHeroThreeShader() {
  const canvas = document.getElementById('hero-webgl-canvas');
  if (!canvas || typeof THREE === 'undefined') return;

  const heroSection = document.querySelector('.hero');
  if (!heroSection) return;

  const scene = new THREE.Scene();
  const camera = new THREE.PerspectiveCamera(60, heroSection.clientWidth / heroSection.clientHeight, 1, 1000);
  camera.position.set(0, 50, 180);
  camera.lookAt(0, 0, 0);

  const renderer = new THREE.WebGLRenderer({ canvas, alpha: true, antialias: true });
  renderer.setSize(heroSection.clientWidth, heroSection.clientHeight);
  renderer.setPixelRatio(Math.min(window.devicePixelRatio, 2));

  // Particle Wave Grid Geometry
  const countX = 60;
  const countY = 60;
  const numParticles = countX * countY;
  const positions = new Float32Array(numParticles * 3);
  const scales = new Float32Array(numParticles);
  const colors = new Float32Array(numParticles * 3);

  const goldColor1 = new THREE.Color(0xD4AF37); // Champagne Gold
  const goldColor2 = new THREE.Color(0xF6E6A8); // Light Gold
  const darkNavy = new THREE.Color(0x101E35);   // Deep Navy

  let i = 0, j = 0;
  for (let ix = 0; ix < countX; ix++) {
    for (let iy = 0; iy < countY; iy++) {
      positions[i] = ix * 14 - (countX * 14) / 2; // x
      positions[i + 1] = 0;                       // y
      positions[i + 2] = iy * 14 - (countY * 14) / 2; // z

      scales[j] = 1.0;

      const mixedColor = ix % 3 === 0 ? goldColor2 : (ix % 2 === 0 ? goldColor1 : darkNavy);
      colors[i] = mixedColor.r;
      colors[i + 1] = mixedColor.g;
      colors[i + 2] = mixedColor.b;

      i += 3;
      j++;
    }
  }

  const geometry = new THREE.BufferGeometry();
  geometry.setAttribute('position', new THREE.BufferAttribute(positions, 3));
  geometry.setAttribute('scale', new THREE.BufferAttribute(scales, 1));
  geometry.setAttribute('color', new THREE.BufferAttribute(colors, 3));

  // Custom Particle Shader Material
  const shaderMaterial = new THREE.ShaderMaterial({
    uniforms: {
      uTime: { value: 0 }
    },
    vertexShader: `
      attribute float scale;
      attribute vec3 color;
      varying vec3 vColor;
      uniform float uTime;
      void main() {
        vColor = color;
        vec3 p = position;
        p.y += sin((p.x * 0.05) + uTime * 1.5) * 12.0 + cos((p.z * 0.05) + uTime * 1.2) * 12.0;
        vec4 mvPosition = modelViewMatrix * vec4(p, 1.0);
        gl_PointSize = (scale * 3.5) * (180.0 / -mvPosition.z);
        gl_Position = projectionMatrix * mvPosition;
      }
    `,
    fragmentShader: `
      varying vec3 vColor;
      void main() {
        float d = length(gl_PointCoord - vec2(0.5, 0.5));
        if (d > 0.5) discard;
        float alpha = smoothstep(0.5, 0.05, d) * 0.85;
        gl_FragColor = vec4(vColor, alpha);
      }
    `,
    transparent: true,
    depthWrite: false,
    blending: THREE.AdditiveBlending
  });

  const particles = new THREE.Points(geometry, shaderMaterial);
  scene.add(particles);

  // Mouse Interaction
  let mouseX = 0, mouseY = 0;
  let targetX = 0, targetY = 0;
  window.addEventListener('mousemove', (e) => {
    mouseX = (e.clientX - window.innerWidth / 2) * 0.04;
    mouseY = (e.clientY - window.innerHeight / 2) * 0.04;
  });

  // Animation Loop
  let clock = new THREE.Clock();
  function animate() {
    requestAnimationFrame(animate);
    const elapsedTime = clock.getElapsedTime();

    shaderMaterial.uniforms.uTime.value = elapsedTime;

    targetX += (mouseX - targetX) * 0.05;
    targetY += (mouseY - targetY) * 0.05;

    camera.position.x = targetX * 0.8;
    camera.position.y = 50 - (targetY * 0.4);
    camera.lookAt(0, 0, 0);

    renderer.render(scene, camera);
  }
  animate();

  // Resize Listener
  window.addEventListener('resize', () => {
    if (!heroSection) return;
    camera.aspect = heroSection.clientWidth / heroSection.clientHeight;
    camera.updateProjectionMatrix();
    renderer.setSize(heroSection.clientWidth, heroSection.clientHeight);
  });
}

/* ==========================================================================
   10. Interactive 3D Model Viewer in Hero Section (GLTF/GLB)
   ========================================================================== */
function initHero3DModel() {
  const container = document.getElementById('hero3dWrapper');
  const canvas = document.getElementById('hero-3d-canvas');
  if (!container || !canvas || typeof THREE === 'undefined') return;

  const width = container.clientWidth || 500;
  const height = container.clientHeight || 480;

  // Scene
  const scene = new THREE.Scene();

  // Camera
  const camera = new THREE.PerspectiveCamera(45, width / height, 0.1, 1000);
  camera.position.set(0, 0, 5);

  // Renderer with transparent alpha and tone mapping
  const renderer = new THREE.WebGLRenderer({
    canvas: canvas,
    alpha: true,
    antialias: true,
    powerPreference: 'high-performance'
  });
  renderer.setSize(width, height);
  renderer.setPixelRatio(Math.min(window.devicePixelRatio, 2));
  renderer.outputEncoding = THREE.sRGBEncoding || 3001;
  renderer.toneMapping = THREE.ACESFilmicToneMapping || 4;
  renderer.toneMappingExposure = 1.3;

  // OrbitControls: drag-to-rotate enabled, zoom/pan disabled
  let controls = null;
  if (typeof THREE.OrbitControls !== 'undefined') {
    controls = new THREE.OrbitControls(camera, renderer.domElement);
    controls.enableZoom = false;
    controls.enablePan = false;
    controls.enableDamping = true;
    controls.dampingFactor = 0.05;
    controls.autoRotate = true;
    controls.autoRotateSpeed = 1.2;
    controls.maxPolarAngle = Math.PI / 1.7;
    controls.minPolarAngle = Math.PI / 3;
  }

  // Soft, premium lighting: Ambient + Key Directional + Warm Fill + Rim
  const ambientLight = new THREE.AmbientLight(0xfff8e7, 1.2);
  scene.add(ambientLight);

  const keyLight = new THREE.DirectionalLight(0xffffff, 2.2);
  keyLight.position.set(5, 8, 5);
  scene.add(keyLight);

  const fillLight = new THREE.DirectionalLight(0xd4af37, 1.4);
  fillLight.position.set(-5, -2, -3);
  scene.add(fillLight);

  const rimLight = new THREE.DirectionalLight(0x60a5fa, 0.9);
  rimLight.position.set(0, 5, -5);
  scene.add(rimLight);

  // Model container group
  const modelGroup = new THREE.Group();
  scene.add(modelGroup);

  let loadedModel = null;

  function frameObject(object) {
    const box = new THREE.Box3().setFromObject(object);
    const center = box.getCenter(new THREE.Vector3());
    const size = box.getSize(new THREE.Vector3());

    // Center geometry at origin
    object.position.x += (object.position.x - center.x);
    object.position.y += (object.position.y - center.y);
    object.position.z += (object.position.z - center.z);

    const maxDim = Math.max(size.x, size.y, size.z);
    const fov = camera.fov * (Math.PI / 180);
    let cameraZ = Math.abs(maxDim / 2 / Math.tan(fov / 2)) * 1.5;
    camera.position.set(0, 0, Math.max(cameraZ, 3.8));
    camera.lookAt(0, 0, 0);

    if (controls) {
      controls.target.set(0, 0, 0);
      controls.update();
    }
  }

  // Procedural luxury 3D emblem (Used if model.glb is loading/missing)
  function createLuxuryEmblem() {
    const emblemGroup = new THREE.Group();

    // Outer champagne gold ring
    const ringGeo = new THREE.TorusGeometry(1.35, 0.05, 32, 100);
    const goldMat = new THREE.MeshStandardMaterial({
      color: 0xd4af37,
      metalness: 0.9,
      roughness: 0.15
    });
    const ring = new THREE.Mesh(ringGeo, goldMat);
    emblemGroup.add(ring);

    // Inner intersecting orbital ring
    const innerRingGeo = new THREE.TorusGeometry(1.05, 0.035, 24, 80);
    const innerRing = new THREE.Mesh(innerRingGeo, goldMat);
    innerRing.rotation.x = Math.PI / 3;
    emblemGroup.add(innerRing);

    // Center faceted diamond / icosahedron crystal core
    const coreGeo = new THREE.IcosahedronGeometry(0.65, 1);
    const coreMat = new THREE.MeshPhysicalMaterial({
      color: 0xffe8a3,
      metalness: 0.85,
      roughness: 0.1,
      transmission: 0.6,
      opacity: 0.95,
      transparent: true,
      reflectivity: 0.9
    });
    const core = new THREE.Mesh(coreGeo, coreMat);
    emblemGroup.add(core);

    // Floating micro-particles
    const partGeo = new THREE.BufferGeometry();
    const partCount = 40;
    const pos = new Float32Array(partCount * 3);
    for (let p = 0; p < partCount * 3; p += 3) {
      const angle = Math.random() * Math.PI * 2;
      const radius = 1.5 + Math.random() * 0.5;
      pos[p] = Math.cos(angle) * radius;
      pos[p + 1] = (Math.random() - 0.5) * 1.0;
      pos[p + 2] = Math.sin(angle) * radius;
    }
    partGeo.setAttribute('position', new THREE.BufferAttribute(pos, 3));
    const partMat = new THREE.PointsMaterial({ color: 0xf3e5ab, size: 0.045, transparent: true, opacity: 0.85 });
    const particles = new THREE.Points(partGeo, partMat);
    emblemGroup.add(particles);

    return emblemGroup;
  }

  // Load GLTF / GLB model
  const loader = typeof THREE.GLTFLoader !== 'undefined' ? new THREE.GLTFLoader() : null;
  const modelPaths = ['./model.glb', './assets/model.glb', './model.gltf', './assets/model.gltf'];

  function tryLoadModel(pathIndex) {
    if (!loader || pathIndex >= modelPaths.length) {
      // Fallback luxury 3D emblem
      loadedModel = createLuxuryEmblem();
      modelGroup.add(loadedModel);
      frameObject(loadedModel);
      return;
    }

    const currentPath = modelPaths[pathIndex];
    loader.load(
      currentPath,
      (gltf) => {
        loadedModel = gltf.scene || (gltf.scenes && gltf.scenes[0]) || gltf;
        loadedModel.traverse((child) => {
          if (child.isMesh) {
            child.castShadow = true;
            child.receiveShadow = true;
            if (child.material) {
              child.material.needsUpdate = true;
            }
          }
        });
        modelGroup.add(loadedModel);
        frameObject(loadedModel);
      },
      undefined,
      (err) => {
        // Try next path
        tryLoadModel(pathIndex + 1);
      }
    );
  }

  // Lazy loading observer
  const observer = new IntersectionObserver((entries) => {
    if (entries[0].isIntersecting) {
      tryLoadModel(0);
      observer.disconnect();
    }
  }, { rootMargin: '120px' });
  observer.observe(container);

  // Responsive Resize Listener
  function onResize() {
    if (!container) return;
    const w = container.clientWidth;
    const h = container.clientHeight || 480;
    camera.aspect = w / h;
    camera.updateProjectionMatrix();
    renderer.setSize(w, h);
  }
  window.addEventListener('resize', onResize);

  // Animation Loop
  let isHeroVisible = true;
  const visObserver = new IntersectionObserver((entries) => {
    isHeroVisible = entries[0].isIntersecting;
  });
  visObserver.observe(container);

  function animate() {
    requestAnimationFrame(animate);
    if (!isHeroVisible) return;

    if (controls) {
      controls.update();
    } else if (loadedModel) {
      loadedModel.rotation.y += 0.008;
    }

    renderer.render(scene, camera);
  }
  animate();
}

/* ==========================================================================
   11. Quantum² Scroll-Reveal Motion Engine
   ========================================================================== */
function initScrollReveal() {
  const elements = document.querySelectorAll('.quantum-reveal');
  if (!elements || elements.length === 0) return;

  // Reveal immediately on mobile and tablet (or if prefers-reduced-motion) to prevent blank screen
  if (window.innerWidth <= 1024 || window.matchMedia('(prefers-reduced-motion: reduce)').matches) {
    elements.forEach(el => el.classList.add('revealed'));
    return;
  }

  const observer = new IntersectionObserver((entries, obs) => {
    entries.forEach(entry => {
      if (entry.isIntersecting) {
        entry.target.classList.add('revealed');
        obs.unobserve(entry.target);
      }
    });
  }, {
    threshold: 0.02,
    rootMargin: '120px 0px 50px 0px'
  });

  elements.forEach(el => {
    observer.observe(el);
  });

  // Safety fallback: reveal all elements after 400ms so content is never blank
  setTimeout(() => {
    elements.forEach(el => el.classList.add('revealed'));
  }, 400);
}

/* ==========================================================================
   10. Cookie Consent Banner & Analytics Placeholder
   ========================================================================== */
function initCookieConsentAndAnalytics() {
  const cookieBanner = document.createElement('div');
  cookieBanner.id = 'cookieConsentBanner';
  cookieBanner.style.cssText = 'position:fixed;bottom:0;left:0;width:100%;background:rgba(255,255,255,0.96);backdrop-filter:blur(14px);-webkit-backdrop-filter:blur(14px);color:#09090b;padding:14px 24px calc(14px + env(safe-area-inset-bottom, 0px));display:flex;flex-wrap:wrap;justify-content:space-between;align-items:center;z-index:9999;box-shadow:0 -4px 24px rgba(0,0,0,0.06);border-top:1px solid rgba(0,0,0,0.08);font-family:var(--font-body, "Inter", sans-serif);font-size:14px;';
  cookieBanner.innerHTML = `
    <div style="margin-bottom:8px;font-weight:500;">We use cookies to improve your experience. <a href="/privacy" style="color:var(--color-accent-text, #0369a1);text-decoration:underline;">Learn more</a>.</div>
    <div style="display:flex;gap:10px;">
      <button id="acceptCookiesBtn" style="background:#09090b;color:#fff;border:none;padding:7px 18px;border-radius:99px;cursor:pointer;font-weight:600;font-size:13px;">Accept</button>
      <button id="declineCookiesBtn" style="background:transparent;color:#52525b;border:1px solid #d4d4d8;padding:7px 18px;border-radius:99px;cursor:pointer;font-size:13px;font-weight:500;">Decline</button>
    </div>
  `;
  
  if (!localStorage.getItem('cookieConsent')) {
    document.body.appendChild(cookieBanner);
    document.getElementById('acceptCookiesBtn').addEventListener('click', () => {
      localStorage.setItem('cookieConsent', 'accepted');
      cookieBanner.remove();
      loadAnalytics();
    });
    document.getElementById('declineCookiesBtn').addEventListener('click', () => {
      localStorage.setItem('cookieConsent', 'declined');
      cookieBanner.remove();
    });
  } else if (localStorage.getItem('cookieConsent') === 'accepted') {
    loadAnalytics();
  }
}

function loadAnalytics() {
  // No analytics provider configured.
}

function initDarkMode() {
  const toggleBtn = document.getElementById('darkModeToggle');
  if (!toggleBtn) return;
  
  // Check local storage for preference
  const isDark = localStorage.getItem('theme') === 'dark';
  if (isDark) {
    document.documentElement.classList.add('dark-mode');
  }
  
  toggleBtn.addEventListener('click', () => {
    document.documentElement.classList.toggle('dark-mode');
    if (document.documentElement.classList.contains('dark-mode')) {
      localStorage.setItem('theme', 'dark');
    } else {
      localStorage.setItem('theme', 'light');
    }
  });
}

/* ==========================================================================
   21. Hero Text-Animation Interaction
   ========================================================================== */
function initHeroInteraction() {
  const ring = document.querySelector('.carousel-ring');
  const heroContent = document.querySelector('.alwayzz-hero-content');
  const title = document.querySelector('.alwayzz-title');
  const subtitle = document.querySelector('.alwayzz-subtitle');
  const heroSection = document.querySelector('.alwayzz-hero-section');
  
  if (!ring || !heroContent || !title || !heroSection) return;

  const isReducedMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  if (isReducedMotion) return;

  let targetMouseX = 0;
  let targetMouseY = 0;
  let currentMouseX = 0;
  let currentMouseY = 0;

  heroSection.addEventListener('mousemove', (e) => {
    const rect = heroSection.getBoundingClientRect();
    // Normalize -1 to 1
    targetMouseX = ((e.clientX - rect.left) / rect.width) * 2 - 1;
    targetMouseY = ((e.clientY - rect.top) / rect.height) * 2 - 1;
  });

  heroSection.addEventListener('mouseleave', () => {
    targetMouseX = 0;
    targetMouseY = 0;
  });

  function update() {
    requestAnimationFrame(update);
    
    currentMouseX += (targetMouseX - currentMouseX) * 0.05;
    currentMouseY += (targetMouseY - currentMouseY) * 0.05;

    let cardSwayX = 0;
    let cardSwayZ = 0;
    
    // Retrieve existing CSS animation progress
    const anims = ring.getAnimations ? ring.getAnimations() : [];
    const t = (anims.length > 0 && anims[0].currentTime !== null) ? anims[0].currentTime : performance.now();
    
    // 40s duration (40000ms)
    const progress = (t % 40000) / 40000;
    
    // 12 cards, rotating backwards
    const cardAngle = progress * Math.PI * 2 * 12; 
    
    cardSwayX = Math.sin(cardAngle); 
    cardSwayZ = Math.cos(cardAngle);
    
    // Reduce effect on smaller screens for performance and readability
    const isMobile = window.innerWidth <= 768;
    if (isMobile) {
      title.style.transform = `translate3d(0, 0, 0)`;
      title.style.textShadow = 'none';
      if (subtitle) subtitle.style.transform = `translate3d(0, 0, 0)`;
      heroContent.style.transform = 'none';
      return;
    }

    // Title movement: Opposite to mouse + wobble from card passing
    const titleMaxSwayX = 4; // px
    const titleMouseX = currentMouseX * -12; 
    const titleMouseY = currentMouseY * -6;
    
    const finalTitleX = titleMouseX + (cardSwayX * titleMaxSwayX);
    const finalTitleY = titleMouseY;
    
    // Subtle scale pulsing
    const finalTitleScale = 1 + (cardSwayZ * 0.003) + (currentMouseY * 0.005);
    
    // Subtitle movement: Different depth multiplier
    const subMouseX = currentMouseX * -6;
    const subMouseY = currentMouseY * -3;
    const finalSubX = subMouseX + (cardSwayX * (titleMaxSwayX * 0.4));
    const finalSubY = subMouseY;
    
    // Apply hardware-accelerated transforms
    title.style.transform = `translate3d(${finalTitleX}px, ${finalTitleY}px, 0) scale(${finalTitleScale})`;
    
    // Dynamic soft text shadow when a card passes directly behind the text (Z peaks at 1)
    const cardBehindFactor = Math.max(0, cardSwayZ); 
    const shadowOpacity = cardBehindFactor * 0.15;
    const isDarkMode = document.documentElement.classList.contains('dark-mode');
    const shadowColor = isDarkMode ? '0,0,0' : '255,255,255';
    title.style.textShadow = `0 4px 24px rgba(${shadowColor}, ${shadowOpacity})`;

    if (subtitle) {
      subtitle.style.transform = `translate3d(${finalSubX}px, ${finalSubY}px, 0)`;
    }
    
    // Subtle 3D tilt for the entire hero content
    const tiltX = currentMouseY * 1.5; 
    const tiltY = currentMouseX * -1.5; 
    
    heroContent.style.transform = `perspective(1000px) rotateX(${tiltX}deg) rotateY(${tiltY}deg)`;
    heroContent.style.transformStyle = 'preserve-3d';
  }

  update();
}

/* ==========================================================================
   Sticky Quick-Jump Pill Bar Observer & Scroll Glider
   ========================================================================== */
function initStickyJumpBar() {
  const jumpBar = document.querySelector('.sticky-jump-bar');
  if (!jumpBar) return;

  const pills = jumpBar.querySelectorAll('.jump-pill');
  const sections = [];

  pills.forEach(pill => {
    const hash = pill.getAttribute('href');
    if (hash && hash.startsWith('#')) {
      const target = document.querySelector(hash);
      if (target) {
        sections.push({ pill, target, id: hash });
      }
    }
  });

  if (!sections.length) return;

  const inner = jumpBar.querySelector('.jump-bar-inner');
  const observerOptions = {
    root: null,
    rootMargin: '-20% 0px -60% 0px',
    threshold: 0
  };

  const observer = new IntersectionObserver((entries) => {
    entries.forEach(entry => {
      if (entry.isIntersecting) {
        pills.forEach(p => p.classList.remove('active'));
        const matched = sections.find(s => s.target === entry.target);
        if (matched) {
          matched.pill.classList.add('active');
          if (inner) {
            const pillLeft = matched.pill.offsetLeft;
            const pillWidth = matched.pill.offsetWidth;
            const innerWidth = inner.clientWidth;
            inner.scrollTo({
              left: pillLeft - (innerWidth / 2) + (pillWidth / 2),
              behavior: 'smooth'
            });
          }
        }
      }
    });
  }, observerOptions);

  sections.forEach(s => observer.observe(s.target));
}


/* ==========================================================================
   Delegated handlers (replace inline on* attributes so the CSP can forbid inline script)
   ========================================================================== */
(function () {
  // Broken logo images: try the fallback once, then show the icon placeholder
  document.addEventListener('error', function (e) {
    const img = e.target;
    if (!img || img.tagName !== 'IMG') return;
    const fallback = img.getAttribute('data-fallback-src');
    if (fallback && !img.dataset.fallbackTried && /^https:\/\//i.test(fallback)) {
      img.dataset.fallbackTried = '1';
      img.src = fallback;
      return;
    }
    if (img.hasAttribute('data-logo-fallback')) {
      img.style.display = 'none';
      const fb = img.parentElement && img.parentElement.querySelector('.pub-logo-fallback');
      if (fb) fb.style.display = 'flex';
    }
  }, true);

  // Favourite buttons (capture phase so the card's own click does not fire)
  document.addEventListener('click', function (e) {
    const btn = e.target.closest && e.target.closest('.pub-fav-btn[data-id]');
    if (btn && typeof window.toggleFavorite === 'function') {
      window.toggleFavorite(btn.getAttribute('data-id'), e);
    }
  }, true);

  function runGoal(el) {
    if (typeof window.filterByGoal === 'function') {
      window.filterByGoal(el.getAttribute('data-filter-goal') || '', el.getAttribute('data-filter-search') || '');
    }
  }

  document.addEventListener('click', function (e) {
    if (!e.target.closest) return;
    const goalEl = e.target.closest('[data-filter-goal]');
    if (goalEl) { runGoal(goalEl); return; }
    const action = e.target.closest('[data-action]');
    if (!action) return;
    const name = action.getAttribute('data-action');
    if (name === 'reset-filters') {
      const reset = document.getElementById('btnResetFilters');
      if (reset) reset.click();
    } else if (name === 'close-consultation') {
      const m = document.getElementById('consultationModal');
      if (m) m.classList.remove('open');
      document.body.style.overflow = '';
    }
  });

  document.addEventListener('keydown', function (e) {
    if (e.key !== 'Enter' && e.key !== ' ') return;
    const goalEl = e.target.closest && e.target.closest('[data-filter-goal]');
    if (goalEl && goalEl === e.target) {
      e.preventDefault();
      runGoal(goalEl);
    }
  });
})();

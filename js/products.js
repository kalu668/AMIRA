/**
 * products.js
 * Product catalogue data and rendering helpers for Amira Store.
 */

'use strict';

/** @type {Product[]} */
const PRODUCTS = [
  {
    id: 1,
    name: 'Classic 22K Gold Bangles',
    category: 'bangles',
    material: '22K Yellow Gold',
    price: 1250,
    oldPrice: null,
    badge: 'New',
    rating: 4.8,
    reviewCount: 42,
    image: 'images/bangle-1.jpg',
    imageFallback: '💍',
    description: 'Traditional hand-hammered 22K gold bangles, set of 2.',
    featured: true,
  },
  {
    id: 2,
    name: 'Diamond Solitaire Ring',
    category: 'rings',
    material: '18K White Gold & Diamond',
    price: 3490,
    oldPrice: 3900,
    badge: 'Sale',
    rating: 5.0,
    reviewCount: 18,
    image: 'images/ring-1.jpg',
    imageFallback: '💎',
    description: '0.5 ct brilliant-cut solitaire diamond, certified VVS1.',
    featured: true,
  },
  {
    id: 3,
    name: 'Pearl Drop Earrings',
    category: 'earrings',
    material: '18K Gold & Freshwater Pearl',
    price: 620,
    oldPrice: null,
    badge: null,
    rating: 4.6,
    reviewCount: 31,
    image: 'images/earring-1.jpg',
    imageFallback: '🌸',
    description: 'Elegant freshwater pearl drops in 18K gold settings.',
    featured: true,
  },
  {
    id: 4,
    name: 'Layered Gold Necklace',
    category: 'necklaces',
    material: '18K Yellow Gold',
    price: 870,
    oldPrice: 1050,
    badge: 'Sale',
    rating: 4.7,
    reviewCount: 27,
    image: 'images/necklace-1.jpg',
    imageFallback: '📿',
    description: 'Delicate three-layer chain necklace, 45 cm length.',
    featured: false,
  },
  {
    id: 5,
    name: 'Emerald Tennis Bracelet',
    category: 'bracelets',
    material: '14K White Gold & Emerald',
    price: 2100,
    oldPrice: null,
    badge: null,
    rating: 4.9,
    reviewCount: 14,
    image: 'images/bracelet-1.jpg',
    imageFallback: '💚',
    description: 'Channel-set natural emeralds in a sleek tennis bracelet.',
    featured: false,
  },
  {
    id: 6,
    name: 'Infinity Gold Pendant',
    category: 'necklaces',
    material: '14K Yellow Gold',
    price: 480,
    oldPrice: null,
    badge: 'New',
    rating: 4.5,
    reviewCount: 56,
    image: 'images/pendant-1.jpg',
    imageFallback: '∞',
    description: 'Minimalist infinity symbol pendant on a 40 cm cable chain.',
    featured: true,
  },
  {
    id: 7,
    name: 'Sapphire Halo Ring',
    category: 'rings',
    material: '18K White Gold & Sapphire',
    price: 2750,
    oldPrice: null,
    badge: null,
    rating: 4.9,
    reviewCount: 9,
    image: 'images/ring-2.jpg',
    imageFallback: '🔵',
    description: 'Ceylon sapphire surrounded by a pavé diamond halo.',
    featured: false,
  },
  {
    id: 8,
    name: 'Gold Charm Bracelet',
    category: 'bracelets',
    material: '18K Yellow Gold',
    price: 930,
    oldPrice: 1100,
    badge: 'Sale',
    rating: 4.4,
    reviewCount: 33,
    image: 'images/bracelet-2.jpg',
    imageFallback: '🔗',
    description: 'Customisable charm bracelet with 5 starter charms included.',
    featured: false,
  },
];

/** Format a number as a currency string (USD). */
function formatPrice(amount) {
  return new Intl.NumberFormat('en-US', {
    style: 'currency',
    currency: 'USD',
    minimumFractionDigits: 0,
    maximumFractionDigits: 0,
  }).format(amount);
}

/**
 * Render a star rating string (filled + empty stars).
 * @param {number} rating  0–5
 * @returns {string}
 */
function renderStars(rating) {
  const full  = Math.floor(rating);
  const half  = rating % 1 >= 0.5 ? 1 : 0;
  const empty = 5 - full - half;
  return '★'.repeat(full) + (half ? '½' : '') + '☆'.repeat(empty);
}

/**
 * Build a product-card DOM element.
 * @param {Product} product
 * @returns {HTMLElement}
 */
function createProductCard(product) {
  const article = document.createElement('article');
  article.className = 'product-card';
  article.dataset.id = product.id;

  const badgeHTML = product.badge
    ? `<span class="product-badge${product.badge === 'Sale' ? ' badge-sale' : ''}">${escapeHTML(product.badge)}</span>`
    : '';

  const oldPriceHTML = product.oldPrice
    ? `<span class="product-price-old">${formatPrice(product.oldPrice)}</span>`
    : '';

  const discount = product.oldPrice
    ? Math.round((1 - product.price / product.oldPrice) * 100)
    : 0;

  const discountTag = discount > 0
    ? `<span class="product-badge badge-sale" style="position:static;font-size:.65rem">-${discount}%</span>`
    : '';

  article.innerHTML = `
    <div class="product-image-wrap">
      <img
        src="${escapeAttr(product.image)}"
        alt="${escapeAttr(product.name)}"
        loading="lazy"
        onerror="this.style.display='none';this.nextElementSibling.style.display='flex'"
      >
      <div style="display:none;align-items:center;justify-content:center;font-size:3rem;height:100%;background:var(--gray-100)" aria-hidden="true">${product.imageFallback}</div>
      ${badgeHTML}
      <button class="product-wishlist" aria-label="Add ${escapeAttr(product.name)} to wishlist" data-id="${product.id}" title="Save to wishlist">♡</button>
    </div>
    <div class="product-info">
      <span class="product-category-tag">${escapeHTML(product.category)}</span>
      <h3 class="product-name">${escapeHTML(product.name)}</h3>
      <span class="product-material">${escapeHTML(product.material)}</span>
      <div class="product-rating">
        <span class="stars" aria-label="${product.rating} stars">${renderStars(product.rating)}</span>
        <span>(${product.reviewCount})</span>
      </div>
      <div class="product-price-row">
        <span class="product-price">${formatPrice(product.price)}</span>
        ${oldPriceHTML}
        ${discountTag}
      </div>
    </div>
    <div class="product-actions">
      <button class="btn btn-primary add-to-cart-btn" data-id="${product.id}">
        🛒 Add to Cart
      </button>
    </div>
  `;

  // Wishlist toggle
  const wishBtn = article.querySelector('.product-wishlist');
  wishBtn.addEventListener('click', () => toggleWishlist(product.id, wishBtn));

  // Add to cart
  const cartBtn = article.querySelector('.add-to-cart-btn');
  cartBtn.addEventListener('click', () => Cart.add(product));

  return article;
}

/** Simple HTML escape to prevent XSS when setting innerHTML. */
function escapeHTML(str) {
  if (str == null) return '';
  return String(str)
    .replace(/&/g, '&amp;')
    .replace(/</g, '&lt;')
    .replace(/>/g, '&gt;')
    .replace(/"/g, '&quot;')
    .replace(/'/g, '&#x27;');
}

/** Escape for use inside HTML attribute values. */
function escapeAttr(str) {
  return escapeHTML(str);
}

/* ── Wishlist (localStorage) ──────────────────────────── */
const Wishlist = {
  key: 'amira_wishlist',

  get() {
    try {
      return JSON.parse(localStorage.getItem(this.key)) || [];
    } catch {
      return [];
    }
  },

  toggle(id) {
    const list = this.get();
    const idx  = list.indexOf(id);
    if (idx === -1) {
      list.push(id);
    } else {
      list.splice(idx, 1);
    }
    localStorage.setItem(this.key, JSON.stringify(list));
    return idx === -1; // true = added
  },

  has(id) {
    return this.get().includes(id);
  },
};

function toggleWishlist(productId, btn) {
  const added = Wishlist.toggle(productId);
  btn.textContent = added ? '♥' : '♡';
  btn.classList.toggle('active', added);
  btn.setAttribute('aria-label',
    added ? `Remove from wishlist` : `Add to wishlist`);
  Toast.show(added ? '♥ Added to wishlist' : '♡ Removed from wishlist', 'info');
}

/** Restore wishlist state on all rendered cards. */
function restoreWishlistState() {
  document.querySelectorAll('.product-wishlist').forEach(btn => {
    const id = Number(btn.dataset.id);
    if (Wishlist.has(id)) {
      btn.textContent = '♥';
      btn.classList.add('active');
    }
  });
}

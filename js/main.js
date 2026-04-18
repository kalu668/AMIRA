/**
 * main.js
 * Core application logic: Cart, Toast notifications, navigation,
 * and page-specific initialisation for Amira Store.
 */

'use strict';

/* ─────────────────────────────────────────────────────
   Cart Module
   ───────────────────────────────────────────────────── */
const Cart = (() => {
  const STORAGE_KEY = 'amira_cart';

  /** @returns {CartItem[]} */
  function _load() {
    try {
      const raw = localStorage.getItem(STORAGE_KEY);
      if (!raw) return [];
      const parsed = JSON.parse(raw);
      // Validate that we have an array of objects with expected keys
      if (!Array.isArray(parsed)) return [];
      return parsed.filter(item =>
        item &&
        typeof item.id === 'number' &&
        typeof item.name === 'string' &&
        typeof item.price === 'number' &&
        typeof item.qty === 'number' &&
        item.qty > 0
      );
    } catch {
      return [];
    }
  }

  function _save(items) {
    localStorage.setItem(STORAGE_KEY, JSON.stringify(items));
  }

  function getAll() {
    return _load();
  }

  function getCount() {
    return _load().reduce((sum, item) => sum + item.qty, 0);
  }

  /**
   * Add a product to the cart (or increase qty if already present).
   * @param {Product} product
   * @param {number}  [qty=1]
   */
  function add(product, qty = 1) {
    if (!product || typeof product.id !== 'number') return;
    const items = _load();
    const existing = items.find(i => i.id === product.id);
    if (existing) {
      existing.qty += qty;
    } else {
      items.push({
        id:       product.id,
        name:     product.name,
        price:    product.price,
        material: product.material || '',
        image:    product.image || '',
        imageFallback: product.imageFallback || '',
        qty,
      });
    }
    _save(items);
    _updateBadge();
    Toast.show(`"${product.name}" added to cart 🛒`, 'success');
  }

  /**
   * Update quantity for a cart item.
   * @param {number} id
   * @param {number} delta  positive or negative
   */
  function updateQty(id, delta) {
    const items = _load();
    const item  = items.find(i => i.id === id);
    if (!item) return;
    item.qty = Math.max(1, item.qty + delta);
    _save(items);
    _updateBadge();
  }

  /**
   * Remove an item from the cart.
   * @param {number} id
   */
  function remove(id) {
    const items = _load().filter(i => i.id !== id);
    _save(items);
    _updateBadge();
  }

  function clear() {
    localStorage.removeItem(STORAGE_KEY);
    _updateBadge();
  }

  function _updateBadge() {
    const count = getCount();
    document.querySelectorAll('.cart-badge').forEach(badge => {
      badge.textContent  = count > 99 ? '99+' : String(count);
      badge.style.display = count === 0 ? 'none' : 'flex';
      // Trigger animation
      badge.classList.remove('bump');
      void badge.offsetWidth; // reflow
      if (count > 0) badge.classList.add('bump');
    });
  }

  return { getAll, getCount, add, updateQty, remove, clear };
})();

/* ─────────────────────────────────────────────────────
   Toast Module
   ───────────────────────────────────────────────────── */
const Toast = (() => {
  let container;

  function _getContainer() {
    if (!container) {
      container = document.createElement('div');
      container.className = 'toast-container';
      container.setAttribute('role', 'status');
      container.setAttribute('aria-live', 'polite');
      document.body.appendChild(container);
    }
    return container;
  }

  /**
   * @param {string} message
   * @param {'success'|'error'|'info'} [type='info']
   * @param {number}  [duration=3000]
   */
  function show(message, type = 'info', duration = 3000) {
    const el = document.createElement('div');
    el.className = `toast toast-${type}`;
    el.textContent = message;

    _getContainer().appendChild(el);

    const timer = setTimeout(() => {
      el.classList.add('fade-out');
      el.addEventListener('animationend', () => el.remove(), { once: true });
    }, duration);

    // Allow dismissal on click
    el.addEventListener('click', () => {
      clearTimeout(timer);
      el.remove();
    });
  }

  return { show };
})();

/* ─────────────────────────────────────────────────────
   Navigation helpers
   ───────────────────────────────────────────────────── */
function initNav() {
  // Highlight active page link
  const currentPath = window.location.pathname.split('/').pop() || 'index.html';
  document.querySelectorAll('.nav-link').forEach(link => {
    const href = link.getAttribute('href');
    if (href === currentPath || (currentPath === '' && href === 'index.html')) {
      link.classList.add('active');
      link.setAttribute('aria-current', 'page');
    }
  });

  // Mobile hamburger
  const hamburger = document.querySelector('.hamburger');
  const nav       = document.querySelector('.main-nav');
  if (hamburger && nav) {
    hamburger.addEventListener('click', () => {
      const isOpen = nav.classList.toggle('open');
      hamburger.classList.toggle('open', isOpen);
      hamburger.setAttribute('aria-expanded', String(isOpen));
      document.body.style.overflow = isOpen ? 'hidden' : '';
    });

    // Close nav when a link is clicked (mobile)
    nav.querySelectorAll('.nav-link').forEach(link => {
      link.addEventListener('click', () => {
        nav.classList.remove('open');
        hamburger.classList.remove('open');
        hamburger.setAttribute('aria-expanded', 'false');
        document.body.style.overflow = '';
      });
    });

    // Close nav on outside click
    document.addEventListener('click', e => {
      if (nav.classList.contains('open') &&
          !nav.contains(e.target) &&
          !hamburger.contains(e.target)) {
        nav.classList.remove('open');
        hamburger.classList.remove('open');
        hamburger.setAttribute('aria-expanded', 'false');
        document.body.style.overflow = '';
      }
    });
  }

  // Cart badge: initialise count
  Cart.getCount(); // triggers badge update indirectly via DOM ready
  const count = Cart.getCount();
  document.querySelectorAll('.cart-badge').forEach(badge => {
    badge.textContent   = count > 99 ? '99+' : String(count);
    badge.style.display = count === 0 ? 'none' : 'flex';
  });
}

/* ─────────────────────────────────────────────────────
   Home Page – Featured Products
   ───────────────────────────────────────────────────── */
function initHomePage() {
  const grid = document.getElementById('featured-products-grid');
  if (!grid) return;

  const featured = PRODUCTS.filter(p => p.featured);
  featured.forEach(p => grid.appendChild(createProductCard(p)));
  restoreWishlistState();
}

/* ─────────────────────────────────────────────────────
   Products Page – Catalogue with filtering & sorting
   ───────────────────────────────────────────────────── */
function initProductsPage() {
  const grid       = document.getElementById('products-grid');
  const countEl    = document.getElementById('products-count');
  const sortSelect = document.getElementById('sort-select');
  if (!grid) return;

  let activeCategory = 'all';
  let activeSort     = 'featured';
  let minPrice       = 0;
  let maxPrice       = Infinity;

  function getFiltered() {
    return PRODUCTS
      .filter(p => {
        if (activeCategory !== 'all' && p.category !== activeCategory) return false;
        if (p.price < minPrice || p.price > maxPrice) return false;
        return true;
      })
      .sort((a, b) => {
        switch (activeSort) {
          case 'price-asc':  return a.price - b.price;
          case 'price-desc': return b.price - a.price;
          case 'rating':     return b.rating - a.rating;
          case 'name':       return a.name.localeCompare(b.name);
          default:           return (b.featured ? 1 : 0) - (a.featured ? 1 : 0);
        }
      });
  }

  function render() {
    grid.innerHTML = '';
    const list = getFiltered();

    if (countEl) {
      countEl.textContent = `${list.length} product${list.length !== 1 ? 's' : ''} found`;
    }

    if (list.length === 0) {
      grid.innerHTML = '<p style="grid-column:1/-1;text-align:center;color:var(--gray-600);padding:3rem">No products match your filters.</p>';
      return;
    }

    list.forEach(p => grid.appendChild(createProductCard(p)));
    restoreWishlistState();
  }

  // Sort select
  if (sortSelect) {
    sortSelect.addEventListener('change', () => {
      activeSort = sortSelect.value;
      render();
    });
  }

  // Category filter buttons / cards
  document.querySelectorAll('[data-category-filter]').forEach(btn => {
    btn.addEventListener('click', () => {
      activeCategory = btn.dataset.categoryFilter;
      document.querySelectorAll('[data-category-filter]').forEach(b =>
        b.classList.toggle('active', b.dataset.categoryFilter === activeCategory)
      );
      render();
    });
  });

  // Price range filter
  const minInput = document.getElementById('price-min');
  const maxInput = document.getElementById('price-max');

  function applyPriceFilter() {
    const minVal = parseFloat(minInput ? minInput.value : '') || 0;
    const maxVal = parseFloat(maxInput ? maxInput.value : '') || Infinity;
    minPrice = isNaN(minVal) ? 0 : minVal;
    maxPrice = isNaN(maxVal) || maxVal <= 0 ? Infinity : maxVal;
    render();
  }

  if (minInput) minInput.addEventListener('input', applyPriceFilter);
  if (maxInput) maxInput.addEventListener('input', applyPriceFilter);

  // Mobile filter toggle
  const filterToggle  = document.getElementById('filter-toggle');
  const filterSidebar = document.getElementById('filter-sidebar');
  if (filterToggle && filterSidebar) {
    filterToggle.addEventListener('click', () => {
      filterSidebar.classList.toggle('mobile-open');
    });
  }

  // Initial render
  render();
}

/* ─────────────────────────────────────────────────────
   Cart Page
   ───────────────────────────────────────────────────── */
function initCartPage() {
  const cartContent = document.getElementById('cart-content');
  if (!cartContent) return;

  const TAX_RATE     = 0.08;
  const FREE_SHIP_AT = 500;

  function render() {
    const items = Cart.getAll();
    cartContent.innerHTML = '';

    if (items.length === 0) {
      cartContent.innerHTML = `
        <div class="empty-cart">
          <div class="empty-cart-icon">🛍️</div>
          <h2>Your cart is empty</h2>
          <p>Discover our beautiful collection and add something special.</p>
          <a href="products.html" class="btn btn-primary" style="margin-top:1.2rem">Browse Products</a>
        </div>`;
      return;
    }

    const subtotal = items.reduce((s, i) => s + i.price * i.qty, 0);
    const shipping  = subtotal >= FREE_SHIP_AT ? 0 : 25;
    const tax       = subtotal * TAX_RATE;
    const total     = subtotal + shipping + tax;

    // Build the table
    const tableHTML = `
      <div class="cart-table">
        <div class="cart-table-head" aria-hidden="true">
          <span>Product</span>
          <span>Qty</span>
          <span>Price</span>
          <span></span>
        </div>
        ${items.map(item => `
          <div class="cart-row" data-id="${item.id}">
            <div class="cart-product-info">
              <img
                src="${escapeAttr(item.image)}"
                alt="${escapeAttr(item.name)}"
                class="cart-product-img"
                onerror="this.style.display='none'"
                loading="lazy"
              >
              <div>
                <div class="cart-product-name">${escapeHTML(item.name)}</div>
                <div class="cart-product-meta">${escapeHTML(item.material)}</div>
              </div>
            </div>
            <div class="qty-control">
              <button class="qty-btn" data-action="dec" data-id="${item.id}" aria-label="Decrease quantity">−</button>
              <span class="qty-value" aria-label="Quantity: ${item.qty}">${item.qty}</span>
              <button class="qty-btn" data-action="inc" data-id="${item.id}" aria-label="Increase quantity">+</button>
            </div>
            <span class="cart-line-price">${formatPrice(item.price * item.qty)}</span>
            <button class="cart-remove-btn" data-id="${item.id}" aria-label="Remove ${escapeAttr(item.name)} from cart">✕</button>
          </div>`).join('')}
      </div>`;

    const summaryHTML = `
      <aside class="cart-summary" aria-label="Order summary">
        <h2>Order Summary</h2>
        <div class="summary-row">
          <span>Subtotal (${items.reduce((s, i) => s + i.qty, 0)} items)</span>
          <span>${formatPrice(subtotal)}</span>
        </div>
        <div class="summary-row">
          <span>Shipping</span>
          <span>${shipping === 0 ? '<strong style="color:var(--success)">Free</strong>' : formatPrice(shipping)}</span>
        </div>
        ${shipping > 0 ? `<p style="font-size:.78rem;color:var(--gray-600);margin-bottom:.5rem">Add ${formatPrice(FREE_SHIP_AT - subtotal)} more for free shipping.</p>` : ''}
        <div class="summary-row">
          <span>Tax (8%)</span>
          <span>${formatPrice(tax)}</span>
        </div>
        <div class="summary-row total">
          <span>Total</span>
          <span class="price">${formatPrice(total)}</span>
        </div>
        <div class="coupon-row">
          <input type="text" class="coupon-input" id="coupon-input" placeholder="Coupon code" aria-label="Coupon code">
          <button class="btn btn-outline" id="coupon-apply-btn">Apply</button>
        </div>
        <button class="btn btn-primary checkout-btn" id="checkout-btn">Proceed to Checkout</button>
        <a href="products.html" class="btn btn-outline" style="width:100%;margin-top:.6rem;text-align:center">Continue Shopping</a>
      </aside>`;

    const wrapper = document.createElement('div');
    wrapper.className = 'cart-layout';
    wrapper.innerHTML = tableHTML + summaryHTML;
    cartContent.appendChild(wrapper);

    // Qty buttons
    cartContent.querySelectorAll('.qty-btn').forEach(btn => {
      btn.addEventListener('click', () => {
        const id    = Number(btn.dataset.id);
        const delta = btn.dataset.action === 'inc' ? 1 : -1;
        Cart.updateQty(id, delta);
        render();
      });
    });

    // Remove buttons
    cartContent.querySelectorAll('.cart-remove-btn').forEach(btn => {
      btn.addEventListener('click', () => {
        const id = Number(btn.dataset.id);
        const item = Cart.getAll().find(i => i.id === id);
        Cart.remove(id);
        Toast.show(`Removed "${item ? item.name : 'item'}" from cart`, 'info');
        render();
      });
    });

    // Coupon
    const couponBtn = document.getElementById('coupon-apply-btn');
    if (couponBtn) {
      couponBtn.addEventListener('click', () => {
        const code = document.getElementById('coupon-input').value.trim().toUpperCase();
        if (code === 'AMIRA10') {
          Toast.show('✅ Coupon applied: 10% off!', 'success');
        } else if (code === '') {
          Toast.show('Please enter a coupon code.', 'error');
        } else {
          Toast.show('Invalid coupon code.', 'error');
        }
      });
    }

    // Checkout
    const checkoutBtn = document.getElementById('checkout-btn');
    if (checkoutBtn) {
      checkoutBtn.addEventListener('click', () => {
        Toast.show('🚧 Checkout coming soon — stay tuned!', 'info', 4000);
      });
    }
  }

  render();
}

/* ─────────────────────────────────────────────────────
   Contact Page
   ───────────────────────────────────────────────────── */
function initContactPage() {
  const form = document.getElementById('contact-form');
  if (!form) return;

  const fields = {
    name:    { el: form.querySelector('#contact-name'),    errorId: 'name-error' },
    email:   { el: form.querySelector('#contact-email'),   errorId: 'email-error' },
    subject: { el: form.querySelector('#contact-subject'), errorId: 'subject-error' },
    message: { el: form.querySelector('#contact-message'), errorId: 'message-error' },
  };

  function showError(field, msg) {
    const errEl = document.getElementById(field.errorId);
    field.el.classList.add('error');
    if (errEl) {
      errEl.textContent = msg;
      errEl.classList.add('visible');
    }
  }

  function clearError(field) {
    field.el.classList.remove('error');
    const errEl = document.getElementById(field.errorId);
    if (errEl) errEl.classList.remove('visible');
  }

  function validateEmail(value) {
    // Reasonably strict pattern without catastrophic backtracking
    return /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(value);
  }

  function validate() {
    let valid = true;

    Object.values(fields).forEach(f => clearError(f));

    const nameVal = fields.name.el.value.trim();
    if (nameVal.length < 2) {
      showError(fields.name, 'Please enter your full name (at least 2 characters).');
      valid = false;
    }

    const emailVal = fields.email.el.value.trim();
    if (!validateEmail(emailVal)) {
      showError(fields.email, 'Please enter a valid email address.');
      valid = false;
    }

    const subjectVal = fields.subject.el.value.trim();
    if (subjectVal.length < 3) {
      showError(fields.subject, 'Please enter a subject.');
      valid = false;
    }

    const msgVal = fields.message.el.value.trim();
    if (msgVal.length < 10) {
      showError(fields.message, 'Message must be at least 10 characters.');
      valid = false;
    }

    return valid;
  }

  // Live validation on blur
  Object.values(fields).forEach(field => {
    if (field.el) {
      field.el.addEventListener('blur', () => validate());
    }
  });

  form.addEventListener('submit', e => {
    e.preventDefault();
    if (validate()) {
      Toast.show('✅ Message sent! We\'ll be in touch within 24 hours.', 'success', 5000);
      form.reset();
      Object.values(fields).forEach(f => clearError(f));
    } else {
      Toast.show('Please fix the errors before submitting.', 'error');
      // Focus the first invalid field
      const firstInvalid = Object.values(fields).find(f =>
        f.el && f.el.classList.contains('error')
      );
      if (firstInvalid) firstInvalid.el.focus();
    }
  });
}

/* ─────────────────────────────────────────────────────
   Newsletter Form (all pages)
   ───────────────────────────────────────────────────── */
function initNewsletter() {
  document.querySelectorAll('.newsletter-form').forEach(form => {
    form.addEventListener('submit', e => {
      e.preventDefault();
      const input = form.querySelector('.newsletter-input');
      const email = input ? input.value.trim() : '';
      if (!email || !/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(email)) {
        Toast.show('Please enter a valid email address.', 'error');
        return;
      }
      Toast.show('🎉 Subscribed! Thank you for joining Amira.', 'success', 5000);
      if (input) input.value = '';
    });
  });
}

/* ─────────────────────────────────────────────────────
   Bootstrap
   ───────────────────────────────────────────────────── */
document.addEventListener('DOMContentLoaded', () => {
  initNav();
  initNewsletter();

  const page = document.body.dataset.page;
  switch (page) {
    case 'home':     initHomePage();     break;
    case 'products': initProductsPage(); break;
    case 'cart':     initCartPage();     break;
    case 'contact':  initContactPage();  break;
    default: break;
  }
});

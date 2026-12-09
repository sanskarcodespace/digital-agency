document.addEventListener('click', event => {
  const link = event.target.closest('a[href^="mailto:"], a[href^="tel:"]');
  if (!link) return;
  window.dataLayer = window.dataLayer || [];
  window.dataLayer.push({event: 'contact_attempt', method: link.protocol === 'tel:' ? 'phone' : 'email', page: location.pathname});
});

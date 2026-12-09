const menuButton = document.querySelector('.menubtn');
const navigation = document.querySelector('#navigation');
const groups = Array.from(navigation.querySelectorAll('details'));
function closeMenus() {
  groups.forEach(group => group.open = false);
  navigation.classList.remove('open');
  menuButton.setAttribute('aria-expanded', 'false');
}
menuButton.addEventListener('click', () => {
  const open = navigation.classList.toggle('open');
  menuButton.setAttribute('aria-expanded', String(open));
});
groups.forEach(group => group.addEventListener('toggle', () => {
  if (group.open) groups.filter(other => other !== group).forEach(other => other.open = false);
}));
document.addEventListener('click', event => {
  if (!event.target.closest('header') || event.target.closest('nav a')) closeMenus();
});
document.addEventListener('keydown', event => {
  if (event.key !== 'Escape') return;
  const active = groups.find(group => group.open);
  const mobile = navigation.classList.contains('open');
  closeMenus();
  if (mobile) menuButton.focus();
  else if (active) active.querySelector('summary').focus();
});
document.querySelectorAll('[data-case]').forEach(button => {
  button.addEventListener('click', () => {
    document.querySelectorAll('[data-case]').forEach(choice => {
      const selected = choice === button;
      choice.setAttribute('aria-pressed', String(selected));
      document.getElementById(choice.getAttribute('aria-controls')).hidden = !selected;
    });
  });
});
document.querySelectorAll('.brief').forEach(form => {
  const service = form.elements.service;
  const requested = new URLSearchParams(location.search).get('service');
  if (Array.from(service.options).some(option => option.value === requested)) {
    service.value = requested;
  }
  const fallback = form.querySelector('.draft-fallback');
  form.addEventListener('input', () => { fallback.hidden = true; });
  form.addEventListener('submit', event => {
    event.preventDefault();
    for (const field of [form.elements.business, form.elements.goal]) {
      field.value = field.value.trim();
    }
    if (!form.reportValidity()) return;
    const fields = new FormData(form);
    const body = ['Business name: ' + fields.get('business'), 'Service: ' + service.selectedOptions[0].textContent, 'Desired result: ' + fields.get('goal')].join('\n');
    fallback.querySelector('textarea').value = body;
    fallback.hidden = false;
    window.dataLayer = window.dataLayer || [];
    window.dataLayer.push({event:'contact_attempt', method:'email', page:location.pathname});
    location.href = 'mailto:sanskarsharma0310@gmail.com?subject=Project%20enquiry&body=' + encodeURIComponent(body);
  });
});

const returnTop = document.querySelector('.return-top');
if (returnTop) {
  const updateReturnTop = () => {
    returnTop.hidden = window.scrollY < 240;
  };
  updateReturnTop();
  window.addEventListener('scroll', updateReturnTop, { passive: true });
}

// Mobile menu
document.documentElement.classList.add('js');
const button = document.querySelector('.menu-btn');
button.addEventListener('click', () => {
  const open = document.getElementById('menu').classList.toggle('open');
  button.setAttribute('aria-expanded', open);
});

// No server here, so the form opens WhatsApp with the details filled in.
document.getElementById('appointment-form')?.addEventListener('submit', (e) => {
  e.preventDefault();
  const text = [...new FormData(e.target)].filter(([, v]) => v).map(([k, v]) => `${k}: ${v}`).join('\n');
  window.location.href = `https://wa.me/918708917519?text=${encodeURIComponent(text)}`;
});

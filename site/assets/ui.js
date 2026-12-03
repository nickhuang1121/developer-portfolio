const languageLink = document.querySelector('[data-language]');
if (location.hash && document.getElementById(decodeURIComponentSafe(location.hash.slice(1)))) {
  languageLink.hash = location.hash;
}
languageLink.addEventListener('click', () => {
  try { localStorage.setItem('portfolio-language', languageLink.dataset.language); } catch {}
  languageLink.hash = location.hash;
});

function decodeURIComponentSafe(text) {
  try { return decodeURIComponent(text); } catch { return text; }
}

const menuButton = document.querySelector('.menu-toggle');
const navigation = document.querySelector('#navigation');
function setMenu(open) {
  navigation.classList.toggle('open', open);
  menuButton.setAttribute('aria-expanded', String(open));
}
menuButton.addEventListener('click', () => setMenu(menuButton.getAttribute('aria-expanded') !== 'true'));
navigation.addEventListener('click', () => setMenu(false));
document.addEventListener('keydown', event => {
  if (event.key === 'Escape' && menuButton.getAttribute('aria-expanded') === 'true') {
    setMenu(false);
    menuButton.focus();
  }
});

const slides = [...document.querySelectorAll('.slide')];
let slideIndex = 0;
function selectSlide(direction) {
  slides[slideIndex].hidden = true;
  slideIndex = (slideIndex + direction + slides.length) % slides.length;
  slides[slideIndex].hidden = false;
  document.querySelector('#current').textContent = String(slideIndex + 1).padStart(2, '0');
}
document.querySelectorAll('[data-step]').forEach(button => {
  button.addEventListener('click', () => selectSlide(Number(button.dataset.step)));
});

const lightbox = document.querySelector('.lightbox');
if (lightbox && typeof lightbox.showModal === 'function') {
  const image = lightbox.querySelector('img');
  const caption = lightbox.querySelector('p');
  document.querySelectorAll('[data-full]').forEach(link => {
    link.addEventListener('click', event => {
      event.preventDefault();
      image.src = link.href;
      image.alt = link.dataset.caption;
      caption.textContent = link.dataset.caption;
      lightbox.showModal();
    });
  });
  lightbox.querySelector('.dismiss').addEventListener('click', () => lightbox.close());
  lightbox.addEventListener('click', event => {
    if (event.target === lightbox) lightbox.close();
  });
}

document.documentElement.classList.add('js');

const toggle = document.querySelector('.nav-toggle');
const nav = document.querySelector('.nav');
toggle.addEventListener('click', () => {
  const open = nav.classList.toggle('open');
  toggle.setAttribute('aria-expanded', String(open));
});

// Hero letters: they hop when poked, watch the pointer and are lit by it like a torch.
const characters = document.querySelectorAll('.character');
characters.forEach((character) => {
  character.addEventListener('click', () => character.classList.add('jump'));
  character.addEventListener('animationend', () => character.classList.remove('jump'));
});

const hero = document.querySelector('.hero');
const reducedMotion = matchMedia('(prefers-reduced-motion: reduce)');
if (characters.length) {
  let queued = false;
  addEventListener('pointermove', (event) => {
    if (queued || reducedMotion.matches) return;
    queued = true;
    requestAnimationFrame(() => {
      queued = false;
      const heroBox = hero.getBoundingClientRect();
      hero.style.setProperty('--torch-x', `${event.clientX - heroBox.left}px`);
      hero.style.setProperty('--torch-y', `${event.clientY - heroBox.top}px`);
      characters.forEach((character) => {
        const svg = character.querySelector('svg');
        const box = svg.getBoundingClientRect();
        const scale = svg.viewBox.baseVal.width / box.width;
        const torch = character.querySelector('.torch');
        torch.setAttribute('cx', (event.clientX - box.left) * scale);
        torch.setAttribute('cy', (event.clientY - box.top) * scale);
        const eyes = character.querySelector('.eyes').getBoundingClientRect();
        const angle = Math.atan2(
          event.clientY - (eyes.top + eyes.height / 2),
          event.clientX - (eyes.left + eyes.width / 2),
        );
        const pupils = character.querySelector('.pupils');
        pupils.style.transform = `translate(${Math.cos(angle) * 9}px, ${Math.sin(angle) * 9}px)`;
      });
    });
  }, { passive: true });
}

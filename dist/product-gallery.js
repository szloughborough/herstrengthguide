(() => {
  const gallery = document.querySelector('.gallery');
  const buttons = [...gallery.querySelectorAll('.film button')];
  const frames = [...gallery.querySelectorAll('.frame')];
  let selected = 0;
  function show(index) {
    selected = (index + buttons.length) % buttons.length;
    buttons.forEach((button, i) => {
      button.setAttribute('aria-pressed', String(i === selected));
      frames[i].hidden = i !== selected;
    });
  }
  buttons.forEach((button, i) => {
    button.addEventListener('click', () => show(i));
    button.addEventListener('keydown', event => {
      if (!['ArrowLeft','ArrowRight'].includes(event.key)) return;
      event.preventDefault();
      show(selected + (event.key === 'ArrowRight' ? 1 : -1));
      buttons[selected].focus();
    });
  });
  const stage = gallery.querySelector('.stage');
  let origin;
  stage.addEventListener('touchstart', event => { origin = event.touches[0]; }, {passive:true});
  stage.addEventListener('touchend', event => {
    if (!origin) return;
    const end = event.changedTouches[0], dx = end.clientX - origin.clientX;
    if (Math.abs(dx) > 45 && Math.abs(dx) > Math.abs(end.clientY - origin.clientY)) show(selected + (dx < 0 ? 1 : -1));
    origin = null;
  });
  document.querySelectorAll('.notes button').forEach(button => {
    const panel = document.getElementById(button.getAttribute('aria-controls'));
    function set(open) {
      panel.hidden = !open;
      button.setAttribute('aria-expanded',String(open));
    }
    set(location.hash === '#' + button.parentElement.id);
    button.addEventListener('click', () => set(panel.hidden));
    window.addEventListener('hashchange', () => {
      if (location.hash === '#' + button.parentElement.id) set(true);
    });
  });
})();

(function () {
  for (const gallery of document.querySelectorAll('#cnx-core .ex-photos')) {
    const choices = gallery.querySelectorAll('.ex-tabs button');
    const images = gallery.querySelectorAll('figure');
    choices.forEach((button, selected) => {
      button.addEventListener('click', () => {
        choices.forEach((choice, index) => {
          const active = index === selected;
          choice.setAttribute('aria-pressed', String(active));
          images[index].hidden = !active;
        });
      });
    });
  }
})();

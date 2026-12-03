const demo = document.querySelector('#demo video');
if (demo) {
  if (matchMedia('(max-width: 600px)').matches) demo.poster = '/img/survey-demo-mobile.webp';
  document.querySelector('#watch').addEventListener('click', () => {
    demo.focus({preventScroll: true});
    demo.play().catch(() => {}); // Native controls remain available.
  });
}

const form = document.querySelector('.launch-form');
if (form) {
  form.addEventListener('submit', async event => {
    event.preventDefault();
    const button = form.querySelector('button');
    const status = form.querySelector('[role=status]');
    button.disabled = true;
    status.textContent = 'Saving your email…';
    try {
      const response = await fetch(form.action, {
        method: 'POST',
        body: new URLSearchParams(new FormData(form)),
        headers: {Accept: 'application/json'}
      });
      if (!response.ok || !(await response.json()).saved) throw new Error('Signup failed');
      form.querySelector('.signup-row').hidden = true;
      form.querySelector('label[for]').hidden = true;
      form.reset();
      status.textContent = 'You’re on the launch list. We’ll email you when the trial opens.';
    } catch {
      status.textContent = 'We couldn’t save your email. Try again or contact us at the address below.';
      button.disabled = false;
    }
  });
}

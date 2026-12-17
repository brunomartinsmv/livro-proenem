(() => {
  /* Acordeao exclusivo com animacao suave (respeita prefers-reduced-motion) */
  const accordion = document.querySelector('[data-accordion]');
  if (accordion) {
    const items = Array.from(accordion.querySelectorAll('details.acc-item'));
    const motionQuery = window.matchMedia('(prefers-reduced-motion: reduce)');
    const animations = new WeakMap();
    const easing = 'cubic-bezier(0.22, 1, 0.36, 1)';

    const readOpacity = (el, fallback) => {
      const parsed = parseFloat(getComputedStyle(el).opacity);
      return Number.isNaN(parsed) ? fallback : parsed;
    };

    const cancelCurrent = (details) => {
      const running = animations.get(details);
      if (running) {
        running.onfinish = null;
        running.oncancel = null;
        running.cancel();
        animations.delete(details);
      }
    };

    const closeItem = (details) => {
      if (!details.open) return;
      const panel = details.querySelector('.acc-panel');
      if (!panel || motionQuery.matches || typeof panel.animate !== 'function') {
        details.classList.remove('is-closing');
        details.open = false;
        return;
      }

      const startHeight = panel.getBoundingClientRect().height;
      const startOpacity = readOpacity(panel, 1);
      cancelCurrent(details);
      details.classList.add('is-closing');

      const anim = panel.animate(
        [
          { height: `${startHeight}px`, opacity: startOpacity },
          { height: '0px', opacity: 0 },
        ],
        { duration: 240, easing }
      );
      animations.set(details, anim);

      anim.onfinish = () => {
        if (animations.get(details) !== anim) return;
        details.open = false;
        details.classList.remove('is-closing');
        animations.delete(details);
      };
      anim.oncancel = () => {
        if (animations.get(details) !== anim) return;
        details.classList.remove('is-closing');
        animations.delete(details);
      };
    };

    const openItem = (details) => {
      const panel = details.querySelector('.acc-panel');
      if (!panel || motionQuery.matches || typeof panel.animate !== 'function') {
        details.classList.remove('is-closing');
        details.open = true;
        return;
      }

      const startHeight = details.open ? panel.getBoundingClientRect().height : 0;
      const startOpacity = details.open ? readOpacity(panel, 0) : 0;
      cancelCurrent(details);
      details.classList.remove('is-closing');
      details.open = true;

      const endHeight = panel.scrollHeight;
      const anim = panel.animate(
        [
          { height: `${startHeight}px`, opacity: startOpacity },
          { height: `${endHeight}px`, opacity: 1 },
        ],
        { duration: 280, easing }
      );
      animations.set(details, anim);

      anim.onfinish = () => {
        if (animations.get(details) !== anim) return;
        animations.delete(details);
      };
    };

    items.forEach((details) => {
      /* Remove o agrupamento nativo para permitir animar o fechamento do item anterior */
      details.removeAttribute('name');
      const summary = details.querySelector('summary');
      if (!summary) return;

      summary.addEventListener('click', (event) => {
        event.preventDefault();
        const isClosing = details.classList.contains('is-closing');
        if (details.open && !isClosing) {
          closeItem(details);
          return;
        }
        items.forEach((other) => {
          if (other !== details && other.open && !other.classList.contains('is-closing')) {
            closeItem(other);
          }
        });
        openItem(details);
      });

      /* Mantem exclusividade se o proprio navegador abrir um item (ex.: busca Ctrl+F) */
      details.addEventListener('toggle', () => {
        if (!details.open) return;
        items.forEach((other) => {
          if (other !== details && other.open && !other.classList.contains('is-closing')) {
            closeItem(other);
          }
        });
      });
    });
  }

  /* Botao de copiar citacao (ABNT e BibTeX) */
  const statusEl = document.querySelector('[data-copy-status]');

  document.querySelectorAll('[data-copy-target]').forEach((button) => {
    const originalText = button.textContent;
    let resetTimer = null;

    button.addEventListener('click', async () => {
      const targetId = button.getAttribute('data-copy-target');
      const target = targetId ? document.getElementById(targetId) : null;
      if (!target) return;

      const text = target.textContent.trim();
      let copied = false;

      if (navigator.clipboard && window.isSecureContext) {
        try {
          await navigator.clipboard.writeText(text);
          copied = true;
        } catch {
          copied = false;
        }
      }

      if (!copied) {
        const area = document.createElement('textarea');
        area.value = text;
        area.setAttribute('readonly', '');
        area.style.position = 'fixed';
        area.style.top = '0';
        area.style.left = '0';
        area.style.opacity = '0';
        document.body.appendChild(area);
        area.select();
        try {
          copied = document.execCommand('copy');
        } catch {
          copied = false;
        }
        document.body.removeChild(area);
        button.focus({ preventScroll: true });
      }

      button.textContent = copied ? 'Copiado' : 'Selecione o texto';
      if (statusEl) {
        statusEl.textContent = '';
        window.requestAnimationFrame(() => {
          statusEl.textContent = copied
            ? 'Citação copiada para a área de transferência.'
            : 'Não foi possível copiar automaticamente. Selecione o texto manualmente.';
        });
      }
      if (resetTimer) {
        window.clearTimeout(resetTimer);
      }
      resetTimer = window.setTimeout(() => {
        button.textContent = originalText;
        resetTimer = null;
      }, 2000);
    });
  });
})();

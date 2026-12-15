(() => {
  const notebooks = Array.from(document.querySelectorAll('[data-notebook]'));
  const prevBtn = document.querySelector('[data-nb-prev]');
  const nextBtn = document.querySelector('[data-nb-next]');
  const captionEl = document.querySelector('[data-nb-caption]');

  const descriptions = [
    ['Mecânica (Partes 1 e 2): ', 'unidades, gráficos, vetores, cinemática, leis de Newton, polias, torque e hidrostática.'],
    ['Energia e Gravitação (Partes 3 e 4): ', 'trabalho, potência, conservação de energia, rendimento, leis de Kepler, marés e Universo.'],
    ['Física Básica (obra completa): ', '8 partes, 38 capítulos, guia de uso, simulado ENEM autoral e gabarito comentado.'],
    ['Eletricidade e Magnetismo (Parte 5): ', 'carga, potencial, lei de Ohm, circuitos, consumo elétrico, segurança e indução.'],
    ['Ondas, Óptica e Calor (Partes 6 e 7): ', 'som, espelhos, refração, radiação, calorimetria, gases, máquinas térmicas e clima.']
  ];

  let current = 2;

  function selectNotebook(index) {
    current = (index + notebooks.length) % notebooks.length;
    notebooks.forEach((btn, i) => {
      const active = i === current;
      btn.classList.toggle('is-active', active);
      btn.setAttribute('aria-pressed', active ? 'true' : 'false');
    });
    if (captionEl) {
      const [lead, body] = descriptions[current];
      const strong = document.createElement('strong');
      strong.textContent = lead;
      captionEl.replaceChildren(strong, document.createTextNode(body));
    }
  }

  notebooks.forEach((btn, index) => {
    btn.addEventListener('click', () => selectNotebook(index));
  });

  if (prevBtn) {
    prevBtn.addEventListener('click', () => selectNotebook(current - 1));
  }

  if (nextBtn) {
    nextBtn.addEventListener('click', () => selectNotebook(current + 1));
  }

  // Botao de copiar citacao (sem dependencias nem rastreamento)
  const statusEl = document.querySelector('[data-copy-status]');
  document.querySelectorAll('[data-copy-target]').forEach((button) => {
    const originalText = button.textContent;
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
        area.style.opacity = '0';
        document.body.appendChild(area);
        area.select();
        try {
          copied = document.execCommand('copy');
        } catch {
          copied = false;
        }
        document.body.removeChild(area);
      }

      button.textContent = copied ? 'Copiado' : 'Selecione o texto';
      if (statusEl) {
        statusEl.textContent = copied
          ? 'Citação copiada para a área de transferência.'
          : 'Não foi possível copiar automaticamente. Selecione o texto manualmente.';
      }
      window.setTimeout(() => {
        button.textContent = originalText;
      }, 2000);
    });
  });
})();

(() => {
  const form = document.getElementById('packForm');
  const inputs = [...form.querySelectorAll('input[data-wh]')];
  const total = document.getElementById('wattHours');
  const detail = document.getElementById('packTotal');
  const zh = document.documentElement.lang === 'zh-CN';
  const num = new Intl.NumberFormat(zh ? 'zh-CN' : 'en-US', { maximumFractionDigits: 3 });
  function update() {
    let count = 0, wh = 0, error = false;
    for (const item of inputs) {
      const valid = item.validity.valid && /^\d+$/.test(item.value);
      item.setAttribute('aria-invalid', String(!valid));
      if (!valid) {
        error = true;
        continue;
      }
      count += item.valueAsNumber;
      wh += item.valueAsNumber * Number(item.dataset.wh);
    }
    total.textContent = error ? '—' : num.format(wh) + ' Wh';
    const units = zh ? ' 包' : count === 1 ? ' pack' : ' packs';
    detail.textContent = error
      ? (zh ? '每行请填 0 至 999999 的整数。' : 'Use whole counts from 0 to 999999 on every row.')
      : num.format(count) + units + ' · ' + num.format(wh / 18) + ' Ah · ' + num.format(wh / 1000) + ' kWh';
  }
  document.getElementById('clearCounts').addEventListener('click', () => {
    inputs.forEach(input => { input.value = '0'; });
    update();
  });
  form.addEventListener('submit', event => event.preventDefault());
  form.addEventListener('input', update);
  form.addEventListener('reset', () => setTimeout(update, 0));
  update();
})();

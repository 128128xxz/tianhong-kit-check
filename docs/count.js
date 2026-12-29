(() => {
  const form = document.querySelector('form');
  const controls = [...form.querySelectorAll('input')];
  const complete = document.getElementById('complete');
  const details = document.getElementById('short');
  const zh = document.documentElement.lang === 'zh-CN';
  const names = zh ? ['绿篱机', '电池包', '指定充电器'] : ['Trimmers', 'Batteries', 'Matching chargers'];
  function update() {
    const valid = controls.map(input => {
      const ok = input.validity.valid && /^[0-9]+$/.test(input.value);
      input.setAttribute('aria-invalid', String(!ok));
      return ok;
    });
    if (!valid.every(Boolean)) {
      complete.textContent = '—';
      details.textContent = zh ? '请填写 0 至 999999 的整数。订购套数至少为 1。' :
        'Enter whole numbers from 0 to 999999. Order at least one kit.';
      return;
    }
    const [order, ...received] = controls.map(input => input.valueAsNumber);
    complete.textContent = Math.min(order, ...received) + ' / ' + order;
    const lines = [];
    received.forEach((count, i) => {
      const missing = order - count;
      if (missing) lines.push(names[i] + (zh ? (missing > 0 ? '缺 ' : '多出 ') :
        (missing > 0 ? ' short by ' : ' in excess by ')) + Math.abs(missing) + (zh ? ' 件。' : '.'));
    });
    details.textContent = lines.join(' ') || (zh ? '三项数量均与订单相符。' : 'All three quantities match the order.');
  }
  form.addEventListener('input', update);
  form.addEventListener('reset', () => setTimeout(update, 0));
  form.addEventListener('submit', event => event.preventDefault());
  document.getElementById('print').addEventListener('click', () => window.print());
  update();
})();

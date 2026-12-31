(() => {
  const form = document.getElementById('kitForm');
  const controls = [...form.querySelectorAll('input')];
  const perKit = document.getElementById('packsPerKit');
  const example = document.getElementById('twoPackExample');
  const complete = document.getElementById('complete');
  const details = document.getElementById('short');
  const batteryUse = document.getElementById('batteryUse');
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
      batteryUse.hidden = true;
      batteryUse.textContent = '';
      details.textContent = zh ? '请填非负整数。订购套数至少为 1，电池最多 1,999,998 块，其他各项最多 999,999。' :
        'Enter whole counts. Order at least one kit. Maximums are 1,999,998 batteries and 999,999 for other counts.';
      return;
    }
    const [order, tools, packs, chargers] = controls.map(input => input.valueAsNumber);
    const rate = Number(perKit.value);
    const kits = Math.min(order, tools, Math.floor(packs / rate), chargers);
    const required = order * rate;
    const unused = packs - kits * rate;
    complete.textContent = kits + ' / ' + order;
    batteryUse.hidden = false;
    batteryUse.textContent = zh
      ? `每套 ${rate} 块，共需 ${required} 块。配齐 ${kits} 套后余 ${unused} 块。`
      : `${rate} ${rate === 1 ? 'pack' : 'packs'} per kit · ${required} required · ${unused} unassigned`;
    // Unassigned packs can still be required to complete pending kits.
    const lines = [];
    [order - tools, required - packs, order - chargers].forEach((missing, i) => {
      if (!missing) return;
      const unit = i === 1 ? '块' : '台';
      lines.push(zh ? `${names[i]}${missing > 0 ? '缺' : '多出'} ${Math.abs(missing)} ${unit}。`
        : `${names[i]} ${missing > 0 ? 'short' : 'in excess'} by ${Math.abs(missing)}.`);
    });
    details.textContent = lines.join(' ') || (zh ? '三项数量均与订单相符。' : 'All three quantities match the order.');
  }
  example.addEventListener('click', () => {
    perKit.value = '2';
    [24, 24, 47, 24].forEach((count, i) => { controls[i].value = String(count); });
    update();
  });
  form.addEventListener('input', update);
  perKit.addEventListener('change', update);
  form.addEventListener('reset', () => setTimeout(update, 0));
  form.addEventListener('submit', event => event.preventDefault());
  document.getElementById('print').addEventListener('click', () => window.print());
  document.getElementById('packChoice').hidden = false;
  example.hidden = false;
  update();
})();

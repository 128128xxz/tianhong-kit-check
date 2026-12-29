(() => {
  const get = id => document.getElementById(id);
  const form = get('receiptForm');
  if (!form) return;
  const zh = document.documentElement.lang === 'zh-CN';
  const format = new Intl.NumberFormat(zh ? 'zh-CN' : 'en-US').format;
  const fields = ['line-order', 'line-matched', 'line-other'].map(get);
  function calculate() {
    const [order, matched, other] = fields.map(input => {
      const valid = input.validity.valid && /^\d+$/.test(input.value);
      input.setAttribute('aria-invalid', String(!valid));
      return valid ? input.valueAsNumber : NaN;
    });
    if (![order, matched, other].every(Number.isInteger)) {
      get('missingPacks').textContent = '—';
      get('matchCount').textContent = zh ? '请输入 0 至 999999 的整包数。' : 'Enter a whole number from 0 to 999999 in each field.';
      get('totalEnergy').textContent = '';
      return;
    }
    const counted = format(Math.min(order, matched));
    const surplus = matched > order ? (zh ? ' · 多收 TH-69966 × ' : ' · Extra TH-69966 × ') + format(matched - order) : '';
    get('missingPacks').textContent = format(Math.max(order - matched, 0));
    get('matchCount').textContent = (zh
      ? `符合订单 ${counted} / ${format(order)} 包 · 另收 ST-50 共 ${format(other)} 包`
      : `Matched ${counted} of ${format(order)} · ${format(other)} ST-50 received separately`) + surplus;
    get('totalEnergy').textContent = (zh ? '订单 ' : 'Ordered ') + format(90 * order) + ' Wh · ' +
      (zh ? '实收 ' : 'Received ') + format(90 * (matched + other)) + ' Wh';
  }
  form.addEventListener('input', calculate);
  form.addEventListener('submit', e => e.preventDefault());
  form.addEventListener('reset', () => setTimeout(calculate, 0));
  calculate();
})();

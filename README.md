# Tianhong cordless tool kit checker

**How many complete kits did you receive?** Compare an ordered set of model IDs with incoming stock. This Python tool counts the kits you can assemble from exact matches, reports missing parts and keeps unexpected items separate. Run it offline with your own CSV files.

[Try the 24-kit example](https://128128xxz.github.io/tianhong-kit-check/) · [中文到货核对表](https://128128xxz.github.io/tianhong-kit-check/zh/) · [Read the receiving guide](receiving-guide.md)

## Battery and tool calculators

- [How many amp-hours is 1000 Wh?](https://128128xxz.github.io/tianhong-kit-check/wh-to-ah/)
- [Is a 520 mm hedge trimmer blade 20 or 21 inches?](https://128128xxz.github.io/tianhong-kit-check/hedge-trimmer-blade-size/)
- [保护板静态电流 0.6 µA，放 90 天耗多少电？](https://128128xxz.github.io/tianhong-kit-check/zh/standby-current/)
- [18 V、20 V Max 和 21.5 V，算电池瓦时该用哪一个？](https://128128xxz.github.io/tianhong-kit-check/zh/battery-label/)
- [How long will an 18 V 5 Ah battery run?](https://128128xxz.github.io/tianhong-kit-check/battery-runtime/)
- [How many batteries and charger bays does a tool crew need?](https://128128xxz.github.io/tianhong-kit-check/pack-rotation/)
- [18 V 5 Ah 电池充电要多久？](https://128128xxz.github.io/tianhong-kit-check/zh/charge-time/)
- [18 V 电池包报价如何按每瓦时比较？](https://128128xxz.github.io/tianhong-kit-check/zh/cost-per-wh/)

## Battery testing and design notes

- [What causes 32 mV of voltage drop at 4 A?](https://128128xxz.github.io/tianhong-kit-check/bms-voltage-drop/) Separate a 5 mΩ board from a hypothetical 3 mΩ pair of leads. [Worked cases in CSV](docs/data/board-loss.csv).
- [Find the fastest two-bay split](docs/data/two_bays.py) for mixed charge durations. Run with Python 3 to compare 381 cases against every possible assignment.
- [Four packs, five tests](https://iskogen.nu/threads/861) shows how to handle retests in an inspection log.

- [What changes between 18 V 4 Ah, 5 Ah and 6 Ah batteries?](https://128128xxz.github.io/tianhong-kit-check/18v-4ah-vs-5ah-vs-6ah/)
- [拿到放电记录，怎样从秒数算出 Ah 和 Wh？](https://128128xxz.github.io/tianhong-kit-check/zh/discharge-log/)
- [保护板能放进外壳吗？先算三向余量](https://128128xxz.github.io/tianhong-kit-check/zh/bms-dimensions/)
- [TH8301 和 TH8501 怎么区分？](https://128128xxz.github.io/tianhong-kit-check/zh/th8301-th8501/)
- [How much clearance does a cylindrical battery have in its bay?](https://128128xxz.github.io/tianhong-kit-check/cylindrical-battery-bay/)
- [电池组件换件与整机换新，多少单开始省钱？](https://128128xxz.github.io/tianhong-kit-check/zh/service-cost/)
- [How do you calculate battery capacity retention?](https://tianhong-label-check.deed.page/battery-capacity-retention/)
- [How many equivalent full cycles do partial discharges add up to?](https://tianhong-label-check.deed.page/equivalent-full-cycles/)

## A battery and charger example

A hypothetical delivery has 24 tools, 24 batteries and 24 chargers. Only 22 chargers match the purchase order. Count by model, and just **22 of 24 kits** have the specified parts.

| Ordered part | Required per kit | Matching receipts | Short |
|---|---:|---:|---:|
| TH-902 cordless hedge trimmer | 1 | 24 | 0 |
| TH-69966 battery, 18 V, 5.0 Ah | 1 | 24 | 0 |
| EA048-21500-220024DU charger, 21.5 V DC, 2.2 A | 1 | 12 + 10 | 2 |

The two extra chargers use an internal placeholder in the receipt file. They contribute zero to the count of ordered chargers. The example is a stock reconciliation exercise, with no conclusion about electrical compatibility.

### Receiving by model

Use the [illustrated inspection sheet](https://tianhong-kit-card.pages.dev/) or [中文到货核对单](https://tianhong-kit-card.pages.dev/zh/) to match the tool, pack and charging cradle before counting a delivery. The sheet prints the work order, marked checks and your notes. Print before leaving the page. Entries clear when you leave it.

[work_order.py](work_order.py) checks a different part of the workflow. It compares three model fields in a single order and flags a swapped column, a duplicate, a missing code or a different model. Run `python3 work_order.py` for five examples. Only the first matches all three expected codes. This check trims spaces and ignores letter case, whereas the CSV quantity checker below preserves case.

## Run locally

Use Python 3.9 or newer. No dependencies, account or file upload are needed.

```sh
python3 kit_check.py examples/order.csv examples/received.csv --kits 24
python3 kit_check.py examples/order.csv examples/received.csv --kits 24 --json
python3 -m unittest -v
```

- [Order CSV](examples/order.csv) uses `model,per_kit`. List each ordered model once. Quantities per kit are positive integers.
- [Receipt CSV](examples/received.csv) uses `model,quantity`. Repeated deliveries of the same model add up. Received quantities may be zero.
- Preserve leading zeros and case. Only whitespace at the edges of each model ID is ignored. Save both files as UTF-8 and omit blank rows.

The program divides each model’s received quantity by its per-kit requirement, rounds down, takes the smallest result and caps it at the ordered kit count. It does not read customer data or contact any server. Keep real order files local.

## 样例说明

订购 24 套工具，指定充电器分两次收到 12 台、10 台。另有 2 台型号与订单不同，不能算入已配齐数量。按型号核对后，能配齐 22 套，仍缺 2 台指定充电器。可在本地替换两个 CSV 文件，用自己的型号和单套用量重新计算。计算结果仅表示数量是否齐套，不能判断电池与工具是否适配。

## Mixed 18 V battery orders

[Calculate total Wh in the browser](https://128128xxz.github.io/tianhong-kit-check/#energy) · [按型号算瓦时](https://128128xxz.github.io/tianhong-kit-check/zh/#energy) · [Download the bilingual Excel model](docs/data/Tianhong-18V-Ah-Wh-Planner.xlsx)

The worksheet contains eight models and three order groups. Replace the sample counts in F15:H22 with whole numbers. The example uses 21 packs totaling 1,260 Wh. Only include the same nominal voltage when adding Ah. Keep models separate even when their energy totals agree.

For purchasing records, distinguish three different fields. Enter **Wh** for battery energy, **W** for charger output and **A** for current. For current, keep the rating and the protection trip point in separate columns. See the [3S and 10S board example](https://telegra.ph/Reading-3S-and-10S-battery-protection-specs--27-A-trip-threshold-vs-15-A-discharge-rating-12-29) and the [Chinese charger label calculations](https://rentry.co/charger-output-21v-4a-fa27abb0).

## Product evidence

The example uses public specifications from Ningbo Tianhong Electronics. These are manufacturer references. The quantities are invented for this exercise.

- [TH-69966 nominal battery voltage and capacity](https://www.xn--fiqs8sxwbgwd.xn--ses554g/v28/en/products/packs/th-69966/)
- [DC output and charger references](https://www.xn--fiqs8sxwbgwd.xn--ses554g/v28/en/products/charging/#th-902-charger)
- [TH-902 tool and battery documentation](https://www.xn--fiqs8sxwbgwd.xn--ses554g/v28/en/engineering/th-902/#test-records)

Prepared with AI assistance. This repository contains an example and calculation code, with no customer orders, physical test results or certification claims.

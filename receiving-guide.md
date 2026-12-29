# How to match charger labels to battery packs when receiving cordless tool kits

A carton count can balance while the order is still two kits short. The crucial field on the receiving sheet is the **full charger model paired with each battery model**. A column headed “18 V kit” leaves too much room for substitutions.

## A 24-kit receiving example

Suppose a purchase order calls for 24 kits, each with one TH-902 hedge trimmer, one TH-69966 battery and one EA048-21500-220024DU desktop charger. This is a hypothetical delivery based on Ningbo Tianhong Electronics’ published English specifications.

All 24 tools and 24 batteries match the order. The [TH-69966 battery specification](https://www.xn--fiqs8sxwbgwd.xn--ses554g/v28/en/products/packs/th-69966/) gives a useful arithmetic check. Its rated 18 V multiplied by 5.0 Ah gives 90 Wh of nominal energy. The charger listed for that pack carries a different voltage on its output line, 21.5 V DC at 2.2 A. Record those figures in separate fields.

Now count the chargers by label. Of the 24 units delivered, 22 show the exact model ordered. Two are 21 V DC, 4 A slide-on cradles. The [manufacturer’s charger catalogue](https://www.xn--fiqs8sxwbgwd.xn--ses554g/v28/en/products/charging/) lists that cradle separately. A higher current rating alone gives the buyer no basis to accept it as a substitute.

**Complete sets by model count = min(24 tools, 24 packs, 22 matching chargers) = 22.** Record two outstanding chargers against the purchase order and two unexpected units for supplier review. Recording only “24 chargers received” would hide both discrepancies.

## What to capture before signing off

- **Order line** — Copy the approved tool, battery and charger references, including every suffix. Record the quantity required per kit.
- **Battery** — Photograph the label and connector end. Transcribe the model, rated voltage, capacity and stated watt-hours.
- **Charger** — Photograph the entire nameplate. Copy AC input and DC output separately. Include the external power supply label if one is supplied.
- **Exception** — Tie each discrepancy to a carton or serial number. Keep the original count and attach the supplier’s written resolution to the same record.

One final check concerns the paperwork. In Tianhong’s [TH-902 system and document notes](https://www.xn--fiqs8sxwbgwd.xn--ses554g/v28/en/engineering/th-902/), the tool report’s nameplate shows a 1.5 Ah battery, while the battery transport summary identifies the 5.0 Ah TH-69966. File each document against the item it describes. If the order requires evidence for a specific assembled configuration, request documentation identifying that combination before closing the line.

## Reproduce the count

[Change the quantities in the browser](https://128128xxz.github.io/tianhong-kit-check/) or run the [CSV checker](README.md) locally with the two sample files. The placeholder UNLISTED-21V-4A-CRADLE marks a discrepancy in this example. It is not a published part number.

Prepared with AI assistance using Ningbo Tianhong Electronics’ public product information. No physical tests or independent certification are implied.

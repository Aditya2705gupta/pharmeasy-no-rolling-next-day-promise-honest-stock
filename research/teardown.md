# PharmEasy app teardown (Android, 26 Dec 2026, 01:34–01:43)

Walked on Aditya's phone, logged in to his existing account, delivery pincode already set in Gurgaon.
App: `com.phonegap.rxpal`. No other API Holdings app (Thyrocare, Retailio and others) is installed, so
there are no companion-app funnels. Browse only: nothing was ordered, booked, paid, uploaded or sent. One
medicine went into the cart to see the cart and bill, and was removed at the end.

Limits of this walk: the account has no past orders (screen 28), so I could not see order tracking or the
"dispatched / out of stock" states that reviewers complain about. I also did not change the pincode. What
follows is everything a customer sees **before** the order: the promise the app makes.

## Features and funnels found

Bottom tabs: **Home, Categories, Lab Test, Doctor, Savings**. The top-left avatar opens Profile.

| Area | What is there |
|---|---|
| Home | Deliver-to pincode, Plus badge, cart, search (text + camera), Lab Tests / Medicines tiles, "Order via WhatsApp / Prescription / Call", category grid, "Deals of the day" countdown, floating pharma video ad (01–04) |
| Search | Top searches, typeahead with SKUs, results with "Branded Substitute" filter (05–07, 18–19) |
| Product page | Price, per-tablet price, Plus credits, "Delivery by Today, 2:00–3:00 pm", cheaper substitute card, Rx note, quantity picker sold as "month course" (08–12, 20, 34) |
| Cart | Pharma Cart and Lab Cart tabs, coupon banner, discount ladder, free-delivery upsell, bill summary, "Add Delivery Address" (13–16) |
| Prescription order | Upload (camera/gallery), then "Call our Pharmacist" (35) |
| Lab tests (its own sub-app with 5 tabs) | Next slot, health concerns, packages, per-patient pricing, AI "Find my test", order via call/WhatsApp (17, 22–24) |
| Doctor consult | ₹249/₹299 GP consult, specialties, appointments (25) |
| Savings | Plus banner, wallet, refer and earn, coupons (26) |
| Plus | Membership benefits page (33) |
| Profile | Phone, orders, help, wallet, health insights, consultations, devices, refer, saved for later (27) |
| Orders | Medicine and lab tabs, empty state (28) |
| Help | Topic list, delivery FAQs, "Still need help?", chat (29–32) |

Funnels walked: search, product page, cart (stopped at "Add Delivery Address"), prescription order (stopped
before the camera/gallery permission), lab test (stopped at "Book now"), doctor consult (stopped at
"Consult Now"), offers (Savings, Plus), account (Profile, Orders) and help (stopped before starting a chat).
Sign-up/KYC: not seen, because the app opened already logged in.

## Step by step

Taps are counted from the home screen. Seconds are my estimate for a first-time customer.

| Funnel | Step | Screen file | Taps | Seconds | What slowed or confused a customer here |
|---|---|---|---|---|---|
| Home | Land | 01_home.png | 0 | 3 | Half the page is grey loading placeholders on first paint |
| Home | Scroll | 02_home_scroll1.png, 03_home_scroll2.png | 0 | 8 | A floating pharma video ad covers the left third of the category grid until closed |
| Home | Scroll | 04_home_scroll3.png | 1 | 5 | "10 hrs 24 mins left. Hurry!" countdown on deals; no delivery date on any card |
| Search | Open search | 05_search_empty.png | 1 | 2 | Clean: top categories and top searches |
| Search | Type "telma" | 06_search_typeahead.png | 1 | 4 | Good typeahead; a PharmEasy promo push notification covered the box mid-typing |
| Search | All results | 07_search_results.png | 2 | 5 | Header says "Express delivery to <pincode>" but no card shows stock or a date. The cheaper substitute gets the filled button, the brand you searched for gets the outline one |
| Product page | Open Telma 40 | 08_pdp_top.png | 3 | 6 | "Delivery by **Today, 2:00 pm – 3:00 pm**", shown at 01:35 AM for a prescription drug, with no stock, seller or "if late" line |
| Product page | Scroll | 09_pdp_scroll.png | 3 | 6 | "Upload prescription **after placing the order**", yet the slot above does not allow for that step |
| Product page | Add to cart | 10_pdp_added.png | 4 | 4 | Quantity sheet "Stay stocked and avoid mid-month refills" (1–7 strips) is helpful, but nothing says if 3 strips are in stock |
| Product page | Pick 3 strips | 11_pdp_qty3.png, 12_pdp_qty3_eta.png | 5–6 | 8 | A full-screen "Save 28% on Substitute ₹165.66 → ₹59.64" sheet pops up, comparing a 30-tablet strip with a 15-tablet strip (sheet not saved; strip sizes visible in 07). After "Keep my original selection" the slot is still Today 2–3 pm |
| Cart | Open cart | 13_cart_top.png | 7 | 3 | Confetti "Yay! You have unlocked 12% OFF" covers the item and the slot |
| Cart | Cart | 14_cart_clean.png | 7 | 8 | "Max Discount Availed" sits directly above "Add items worth ₹346 & unlock 22% off"; "Unlock free delivery by adding ₹347" |
| Cart | Bill | 15_cart_bill.png | 8 | 10 | Banner says "₹178 saved with coupon YOUHEAL", but the coupon line is ₹6.54 (MRP discount ₹71.94, delivery fee ₹109 struck to ₹10). Free delivery is "above ₹1000 MRP" here, "above ₹499" in the Plus box on the same screen, and "add ₹347" above it. Platform fee ₹13 shows up only here |
| Cart | Next step | 15_cart_bill.png | — | — | "Add Delivery Address" is the only way forward. **Stopped** (would change an address) |
| Cart | Lab cart tab | 16_labcart.png | 8 | 2 | Empty state is clear |
| Search (scarce item) | Ozempic results | 18_search_rare_typeahead.png, 19_search_rare_results.png | 3 | 6 | Refrigerated badge is a good touch; still no stock signal |
| Product page (scarce item) | Ozempic 1 mg | 20_pdp_rare.png | 4 | 5 | "Delivery by Today, before 11:00 pm" for a ₹8,099 cold-chain, non-returnable prescription drug, again with no stock or dispatch signal |
| Product page (OTC) | Liv.52 | 34_pdp_otc_same_slot.png | 1 | 4 | Same "Today, 2:00–3:00 pm" slot as the prescription drug, so the slot looks like a blanket promise, not one per item |
| Categories | Tab | 21_categories.png | 1 | 4 | Banner-led; fine |
| Lab test | Tab | 22_labtest_home.png | 1 | 4 | "Next Slot: 06:20 AM, Today" right in the header: a concrete, honest promise |
| Lab test | Packages | 23_labtest_packages.png | 1 | 8 | "Healthy 2026 Checkup ₹849" in the carousel and "Healthy 2026 Full Body Checkup ₹999" in the list: two near-identical names, two prices |
| Lab test | Package page | 24_lab_pdp.png | 2 | 10 | Strong: "Reports: 8 Hrs", next slot, "ON-TIME collection – if delayed, your tests are FREE!". Weak: three prices (₹1649, ₹3599 struck, ₹999 with coupon) and a coach-mark covering them. "Book now" not tapped |
| Prescription | Upload | 35_rx_upload.png | 1 | 8 | Step 2 is "Call our Pharmacist. This is important, to complete your order": a phone call is required. Stopped before the camera/gallery permission |
| Doctor | Tab | 25_doctor.png | 1 | 6 | Banner "starting at ₹249"; the first GP card is ₹299 |
| Offers | Savings | 26_savings.png | 1 | 5 | Plus banner says "Save 6% extra on all medicine orders" |
| Offers | Plus | 33_plus.png | 2 | 6 | Plus page says "Extra 5% credits" on medicines, which doesn't match the 6% one tap earlier |
| Account | Profile | 27_account_menu.png | 2 | 4 | Clear tiles; "Need Help? 24×7 support" |
| Account | Orders | 28_orders_empty.png | 3 | 3 | Empty state is fine; an ad banner sits above it |
| Help | Topics | 29_help_home.png | 3 | 5 | 11+ topics, none called "my order is late / not dispatched" |
| Help | Delivery | 30_help_delivery.png | 4 | 5 | Six FAQs: when will I receive it, delivered but not received, cities, faster delivery, address, charges. Nothing for "not dispatched" or "out of stock" |
| Help | When will I receive it | 31_help_when_receive.png | 5 | 8 | The answer is only "arrives within the estimated delivery date shown at checkout". It says nothing about what happens when that date passes |
| Help | Still need help | 32_help_still_need.png | 6 | 3 | One contact option: Chat. No call, despite "24×7 support" on Profile. Stopped before starting a chat |

## Where customers drop

- **Search:** results (07). The searched brand is visually demoted under the substitute, and nothing says it is in stock.
- **Product page:** the substitute sheet after "Add to cart" (11–12), a full-screen interruption at the moment of intent.
- **Cart:** "Add Delivery Address" (15). The bill has just shown a platform fee, three free-delivery rules and a "₹178 saved" that the lines do not add up to.
- **Prescription order:** step 2, the mandatory pharmacist call (35).
- **Lab test:** the package page (24), where there are three prices and a coach-mark over them.
- **Doctor:** the first GP card (25): ₹299 against the ₹249 in the banner.
- **Offers:** the Plus page (33): 5% against the 6% on Savings.
- **Account:** none worth noting.
- **Help:** "Still need help?" (32) leads only to chat, 6 taps from home, with no FAQ that covers a missed delivery date.

## Friction points

1. **A precise slot with nothing behind it** (08, 14, 20, 34, 12). Every product page and the cart show an
   exact window, "Today, 2:00–3:00 pm". The prescription drug, the OTC supplement and the slot for 3 strips are
   all identical, and the refrigerated Ozempic says "Today, before 11:00 pm". No screen shows stock, which
   pharmacy holds it, or what happens if the slot is missed. For a chronic patient choosing to order today
   rather than walk to a chemist, this slot is the whole decision, and the app gives them nothing to judge it by.
   This matches the review in RESEARCH.md: delivery shown as "next day" every day for 5 days, and "if they
   don't have stock, the app should at least notify 'out of stock'".
2. **The promise skips a step the app itself requires** (09, 35). The product page says the prescription is
   uploaded *after* the order, and the prescription flow says a pharmacist call is "important, to complete your
   order". Neither step moves the 2–3 pm slot. So the first slip comes from the app's own process, before any
   stock issue.
3. **Help cannot explain a missed promise** (29–32). The delivery FAQ only repeats "arrives within the
   estimated date shown at checkout". There is no topic for "not dispatched" or "out of stock", and the only
   contact is chat, 6 taps from home. A customer whose date has slipped has nowhere self-serve to go. This
   matches the "maze to try get help" review in RESEARCH.md.
4. **Savings maths that does not add up** (14, 15). "₹178 saved with coupon YOUHEAL" while the coupon line is
   ₹6.54. "Max discount availed" sits next to "unlock 22% off". Free delivery has three thresholds (add ₹347,
   above ₹1000 MRP, Plus above ₹499). A customer who is checking the bill can't tell what they will pay.
5. **The substitute push interrupts the add** (07, 11). A full-screen sheet compares ₹165.66 for 30 tablets with
   ₹59.64 for 15 tablets as "Save 28%". The per-tablet saving is real, but the headline strip prices are not
   like for like, and the sheet lands right after the customer has picked their own brand.

## What the app does well

- The lab-test side already makes an honest promise: "Next slot 06:20 AM", "Reports: 8 Hrs" and "if delayed,
  your tests are FREE" (22, 24). Medicines could reuse this pattern directly.
- Search is fast and forgiving (06), and results show the per-tablet price (07). The quantity picker sells
  "month courses" to chronic patients (10). The bill is broken down line by line (15).
- A refrigerated badge and "temperature-controlled delivery" on cold-chain drugs (19, 20).

## Privacy

Every saved screen was checked. The pincode/city shows on 01, 07, 08, 09 (clipped under the header), 10, 12,
19, 20, 21, 22, 24 and 34. 27 shows Aditya's phone number. 25 shows a real doctor's name. 26 shows his wallet
balance. These stay in `research/screens/` only (gitignored, never committed).

Copied unchanged to `report/screens/`, because they show none of the above: 06, 13, 14, 15, 16, 23, 30, 31,
32, 33, 35 (each was read in full during the walk).

Not copied yet: 08, 20 and 24 (the slot screens) need the pincode cropped out first.
`research/crop_screens.py` does that crop (the boxes are set). Running Python needed an approval that this
unattended run could not get, so run `.venv/bin/python research/crop_screens.py` before the deck uses them.
Until then, use 14_cart_clean.png for the "Today, 2:00–3:00 pm" slot, since it shows the slot without the
pincode.

Personal details removed: yes

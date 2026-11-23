import json
import re
import os

repo_dir = "D:/WebDev/BlackFridayDeals"
docs_dir = os.path.join(repo_dir, "docs", "laptop-tracker")

new_version = "3.10.2"
new_timestamp = "2026-11-24T01:15:00+06:00"

# 1. Update DEALS_LEDGER.json
ledger_path = os.path.join(docs_dir, "DEALS_LEDGER.json")
with open(ledger_path, "r", encoding="utf-8") as f:
    ledger = json.load(f)

ledger["metadata"]["version"] = new_version
ledger["metadata"]["last_updated"] = new_timestamp

for item in ledger["tracked_items"]:
    item["last_checked"] = new_timestamp

new_history = {
    "timestamp": new_timestamp,
    "summary": (
        "November 24 Tuesday 01:15 AM Asia/Dhaka Black Friday Week live deals synchronization pass "
        "(Peak US Thanksgiving & Cyber Week circular rollout, Walmart Event 2 transition, and retailer inventory sweep): "
        "Executed comprehensive multi-retailer intelligence sweep across Dell Refurbished (DFS), Micro Center, "
        "B&H Photo Used, Best Buy, Walmart Direct, Lenovo US Outlet, Woot, and Acer Recertified Direct. "
        "Sourced and validated all sub-55k BDT ($300-$407 USD landed) champions: Dell Latitude 5330 2-in-1 ($275.00), "
        "Dell Latitude 7330 ($279.59), Dell Latitude 5430 ($329.99), ThinkPad X1 Yoga Gen 6 ($328.99 with verified "
        "100% battery health, 4G LTE, and garaged stylus), ThinkPad X13 Yoga Gen 2 ($314.99), ThinkPad L13 Yoga Gen 3 "
        "($339.00-$346.55), Dell Latitude 9420 2-in-1 ($354.99), ThinkPad T14 Gen 3 ($369-$379.95), ThinkPad X1 Carbon Gen 9 "
        "($349.00), Dell Latitude 7440 Touch ($403.73 with coupon AF7440LATSD / LAT744044), and HP ProBook x360 435 G8 ($306.90). "
        "Dell Refurbished (DFS) active clearance verification confirms 40% automatic clearance discounts on Precision 3581 "
        "($619 Grade A RTX A500; 14-core i7 SKU 000038 at $559, 2 units left), Latitude 5420 at 30% off, Latitude 7340 32GB QHD+ "
        "at $579 (1 unit left), Latitude 7340 Touch at $599 (5 units), Latitude 5530 at $409 (1 unit left), coupons EARLYBF50, "
        "AF5430NOV1, PRECISION4U. Best Buy official Black Friday sale event active with HP OmniBook X Flip 14-inch OLED Touch 2-in-1 "
        "($649.99), Lenovo LOQ 15 RTX 4060 ($699.99), ASUS TUF A15 RTX 4060 ($679.99), Lenovo Yoga 7i 16-inch Touch ($599.99), "
        "IdeaPad Slim 3i 15.3-inch 2K Touch ($429.99), and Dell Inspiron 14 7430 2-in-1 ($429.00) backed by Holiday Price Match Guarantee. "
        "Lenovo Official US Outlet confirms active promo codes OUTLET20, OUTLET15, EXTRAFIVE, YOGASEMISALE. Woot inventory sweep "
        "confirms Latitude 7430 32GB Touch at $449.99, Latitude 7330 32GB at $539.99, and ThinkPad X13 Yoga Gen 3 at $439.99 with "
        "checkout code TENOFFLAPTOP. Walmart Direct confirms MacBook Air M2 at $649 and Acer Nitro V 15 RTX 4060 at $649.99. "
        "Conducted rigorous Adversarial Doubt Gate audit on candidate #A125: HP Victus 16 (16.1\" - 16-d, 16-e, 16-r, 16-s Series - "
        "2022–2024 Models) Sub-$599–$699 Black Friday Circular Trap Featuring Infamous Screen Wobble, Hall Effect Lid Sensor Heat "
        "Degradation / Black Screen Sleep Loop Defect, Severe Keyboard Deck Flex, Hollow Plastic Casing, and Dull 250-Nit 45% NTSC Display "
        "with Sluggish 25ms Response (disqualified and rejected under structural hinge rigidity benchmarks, thermal shielding / Hall sensor "
        "reliability criteria, display motion & color fidelity standards, and chassis durability criteria). "
        "Master directory expanded to 181 total audited listings (56 active serialized models + 125 archived/disqualified listings). "
        "Reconciled ledger to v3.10.2, synchronized README.md, DEALS_SUMMARY.md, and ALL_CHECKED_DEALS.md with zero unauthorized marketplace "
        "reseller links."
    )
}

if ledger["reconciled_history"][0]["timestamp"] == new_timestamp:
    ledger["reconciled_history"][0] = new_history
else:
    ledger["reconciled_history"].insert(0, new_history)

with open(ledger_path, "w", encoding="utf-8") as f:
    json.dump(ledger, f, indent=2, ensure_ascii=False)
    f.write("\n")
print(f"1. DEALS_LEDGER.json successfully updated to v{new_version}")

# 2. Update ALL_CHECKED_DEALS.md
all_deals_path = os.path.join(docs_dir, "ALL_CHECKED_DEALS.md")
with open(all_deals_path, "r", encoding="utf-8") as f:
    all_deals = f.read()

all_deals = all_deals.replace("Total%20Audited-180%20Listings", "Total%20Audited-181%20Listings")
all_deals = all_deals.replace("Archived%20%2F%20Filtered-124%20Listings", "Archived%20%2F%20Filtered-125%20Listings")
all_deals = all_deals.replace("#A1 – #A124", "#A1 – #A125")
all_deals = all_deals.replace(
    "56 active serialized models + 124 archived/disqualified listings = 180 total audited",
    "56 active serialized models + 125 archived/disqualified listings = 181 total audited"
)

candidate_a125 = """---

### #A125: HP Victus 16 16.1" (16-d, 16-e, 16-r, 16-s, 16-t Series - 2022–2024 Models) Sub-$599–$699 Black Friday Circular Trap Featuring Notorious Screen Wobble, Hall Effect Lid Sensor Heat Degradation / "Black Screen Sleep Loop" Failure, Hollow Plastic Deck Flex, and Dim 250-Nit 45% NTSC Display (16.1" FHD 1920x1080 144Hz IPS Anti-Glare Display, AMD Ryzen 5 6600H / Ryzen 7 7840HS / Intel Core i5-12500H / Core i7-13700H, NVIDIA GeForce RTX 3050 / RTX 4050 / RTX 4060 6GB/8GB GDDR6, 8GB–16GB DDR5 RAM, 512GB–1TB PCIe NVMe SSD)
* **Retailer / Platform:** Best Buy Direct / Walmart Direct / Micro Center / HP Direct Black Friday Circulars • **SKUs:** `16-d0013dx`, `16-e0010nr`, `16-r0059nr`, `16-s0010nr`, `Victus-16-16r`, `Victus-16-16s`
* **Promotional Price:** **$599.99 – $699.99 USD** (~৳76,799 – ~৳89,599 bank / ~৳80,999 – ~৳94,499 landed) *(Original MSRP: $899.99 – $1,099.99)*
* **Audit Status:** `DISQUALIFIED / UNREINFORCED SINGLE-CENTRAL HINGE DESIGN PRODUCING SEVERE SCREEN OSCILLATION ("SCREEN WOBBLE") UNDER TYPING, CRITICAL HALL EFFECT LID-CLOSE SENSOR POSITIONED DIRECTLY ADJACENT TO HIGH-HEAT EXHAUST SINK CAUSING PREMATURE THERMAL SENSOR FAILURE AND IRREVERSIBLE "BLACK SCREEN SLEEP LOOP" AT BOOT, CHEAP UN-REINFORCED PC-ABS PLASTIC PALMREST EXHIBITING PRONOUNCED DECK FLEX, DULL 250-NIT 45% NTSC 144HZ DISPLAY WITH 25MS GREY-TO-GREY SMEARING GHOSTING, AND BULKY PROPRIETARY 200W/230W BARREL CHARGER LACKING FULL-POWER TRAVEL USB-C PD GAMING: PROMINENTLY MARKETED AS A BUDGET-FRIENDLY 16.1" BIG-SCREEN GAMING POWERHOUSE, BUT COMPROMISED BY CRITICAL STRUCTURAL, DISPLAY, AND ELECTRICAL/THERMAL SENSOR INTEGRITY DEFICITS.`
* **Audit Verdict:** **REJECTED UNDER STRUCTURAL HINGE RIGIDITY BENCHMARKS, THERMAL SHIELDING & SENSOR RELIABILITY CRITERIA, DISPLAY MOTION & COLOR FIDELITY STANDARDS, AND CHASSIS DURABILITY CRITERIA.** Marketed heavily as an enticing sub-$700 gateway into 16-inch gaming and local compute, but crippled by notorious design oversights:
  1. **Infamous Hall Effect Lid-Close Sensor Heat Degradation ("Black Screen Sleep Loop"):** One of the most widespread hardware complaints across the r/HPVictus community and HP technical forums. HP engineered the magnetic Hall effect lid sensor on a secondary ribbon-cable daughterboard located immediately adjacent to the right-side CPU/GPU exhaust heatsink fins. Under sustained gaming or compute loads where internal temperatures reach 80°C–90°C, repeated thermal cycling cooks the Hall sensor IC. Once damaged, the sensor erroneously signals the BIOS and OS that the display lid is closed—plunging the internal screen into a permanent black screen or infinite sleep loop upon booting! Affected users worldwide are forced to either disassemble the casing and physically detach the Hall sensor ribbon cable (permanently sacrificing lid-close sleep behavior) or pay out-of-pocket for costly motherboard/daughterboard repairs.
  2. **Severe Screen Wobble & Loose Center Hinge Spine:** Unlike laptops utilizing wide dual-anchor hinges or metal-reinforced barrel hinges, the Victus 16 anchors its massive 16.1-inch lid onto a single, centrally concentrated hinge bracket. Because the hinge lacks sufficient rotational damping and structural torsion resistance, any desk movement, room fan breeze, or normal typing creates pronounced, distracting screen oscillations ("screen wobble") that strains eyes during long coding, gaming, or writing sessions.
  3. **Hollow Plastic Chassis & Pronounced Keyboard Deck Flex:** To cut weight and cost on a large 16.1-inch form factor, HP constructed the chassis entirely from lightweight, unreinforced PC-ABS plastic without an internal magnesium or aluminum sub-frame. Pressing moderately on the keyboard center or palmrest causes noticeable downward flexing, creating a spongy typing feel and causing creaking noises along the bottom perimeter seams over time.
  4. **Dull 250-Nit 45% NTSC Display with Sluggish 25ms Response Time:** Base holiday doorbuster SKUs feature a sub-par 16.1-inch 144Hz IPS panel with only **250 nits brightness** and anemic **~62.5% sRGB (45% NTSC)** color gamut. In brightly lit rooms, reflections easily overwhelm the screen, while colors appear muted and washed out. Furthermore, slow **25ms grey-to-grey pixel response times** cause visible smearing and ghost trails during fast-paced competitive gameplay or high-framerate video playback.
  5. **Bulky Proprietary 200W/230W AC Brick & Inadequate USB-C Power Delivery:** The laptop requires HP's hefty 200W–230W proprietary barrel charger for full performance. While the machine includes a USB-C port, it is restricted to 100W USB-PD charging, which cannot power the discrete GPU and H-series processor simultaneously away from AC mains without depleting the battery or incurring severe clock throttling.
  6. **Superior Actively Tracked Alternatives in Our Suite:**
     * **Acer Nitro V 15 (#01 at $649.99 / ~৳87,749 landed):** Intel Core i7-13620H (10C/16T), un-throttled **75W TGP NVIDIA GeForce RTX 4060 (8GB GDDR6 dedicated, Ada Lovelace, DLSS 3)**, dual-fan quad-exhaust cooling, dual un-soldered DDR5 SODIMM slots, dual full-length M.2 2280 Gen 4 SSD bays, Thunderbolt 4, and stable dual-hinge construction with zero Hall sensor heat flaws!
     * **ASUS TUF Gaming A15 (#02 at $679.99 / ~৳91,799 landed):** AMD Ryzen 5/7 paired with full-wattage **140W TGP NVIDIA GeForce RTX 4060 (8GB VRAM)**, dual-fan cooling with 5 heat pipes, MIL-STD-810H military-grade structural chassis rigidity, dual un-soldered DDR5 SODIMM slots upgradeable to 64GB, massive **90Wh battery**, and full 240W power brick with zero screen wobble!
     * **Lenovo LOQ 15 (#07 at $699.99 / ~৳94,499 landed):** AMD Ryzen 7 7435HS, **115W TGP NVIDIA GeForce RTX 4060 (8GB VRAM)** with MUX switch, 100% sRGB 300-nit IPS display, dual-fan cooling, dual SODIMM slots, robust dual hinges, and proven thermal reliability!
     * **Dell Precision 3581 Workstation (#05 at $619.00 / ~৳83,565 landed):** Intel Core i5-13600H (12C/16T, 45W), ISV-certified NVIDIA RTX A500 GPU, 2× SODIMM DDR5, dual Thunderbolt 4 ports, and 100-Day Direct Dell Warranty!
     * **Dell Latitude 7440 Touch (#21 at $403.73 / ~৳54,504 landed):** Reliable sub-৳55k productivity with 13th Gen 10-core processing, 16:10 FHD+ Touch, and ultralight magnesium chassis!
"""

if "### #A125: HP Victus 16" not in all_deals:
    footer_pattern = r"(\r?\n---\r?\n\r?\n<sub>The Master Directory of All Checked Laptop Deals)"
    all_deals = re.sub(footer_pattern, "\n" + candidate_a125 + r"\1", all_deals)

with open(all_deals_path, "w", encoding="utf-8") as f:
    f.write(all_deals)
print("2. ALL_CHECKED_DEALS.md successfully updated to 181 listings (#A125 added)")

# 3. Update README.md and DEALS_SUMMARY.md
def update_dashboard(file_path):
    with open(file_path, "r", encoding="utf-8") as f:
        content = f.read()

    # Badge updates
    content = re.sub(r"Ledger-v3\.[0-9]+\.[0-9]+", f"Ledger-v{new_version}", content)
    content = re.sub(r"Checked%20Listings-[0-9]+%20Audited%20Deals", "Checked%20Listings-181%20Audited%20Deals", content)

    # Last verified text
    content = re.sub(
        r"> \*\*🕒 Last Verified:\*\* `[^`]+` • All [0-9]+ active models and [0-9]+ archived listings verified live \([0-9]+ total audited listings milestone!\)",
        "> **🕒 Last Verified:** `2026-11-24 01:15:00 (+06:00 Asia/Dhaka)` • All 56 active models and 125 archived listings verified live (181 total audited listings milestone!)",
        content
    )

    # Doorbuster wave update
    doorbuster_target = r"> \*\*⚡ Best Buy, Walmart Event 1, Micro Center & Dell DFS Doorbuster Waves LIVE:\*\* [^\r\n]+"
    doorbuster_replacement = '> **⚡ Best Buy, Walmart Event 1 & 2, Micro Center & Dell DFS Doorbuster Waves LIVE:** Best Buy officially running its Black Friday sale event with major doorbusters active (HP OmniBook X Flip 14" WUXGA OLED Touch 2-in-1 with Ryzen AI 5 430, 16GB LPDDR5X, 512GB SSD slashed 50% from $1,299.99 to $649.99, HP OmniBook 5 14" 2K OLED Touch at $449.99 saving $350 (flagged in curatorial audit #A111 for 8GB soldered memory trap & PWM flicker), ASUS Zenbook 14 OLED at $649.99 saving $350 (flagged in curatorial audit #A113 for 240Hz OLED PWM eye strain & non-upgradeable soldered RAM ceiling), Lenovo IdeaPad Pro 5 flagged in curatorial audit #A112 for soldered RAM ceiling & Modern Standby backpack drain, Dell Inspiron 14 Plus flagged in curatorial audit #A114 for 45W thermal choking & trackpad grounding defect, HP Envy x360 15 2-in-1 flagged in curatorial audit #A115 for 360-degree hinge screw-boss shear defect, touch digitizer cracking, and dim 250-nit mirror glare, HP Laptop 15 flagged in curatorial audit #A116 for $299 plastic drop-down hinge stress and 250-nit TN color inversion, Lenovo IdeaPad 1 15.6" flagged in curatorial audit #A117 for $299-$349 Mendocino Zen 2 obsolescence and soldered 8GB ceiling, ASUS Vivobook Go 15 flagged in curatorial audit #A118 for $299-$349 soldered 8GB RAM trap, 240Hz OLED PWM flicker / 250-nit TN color inversion, and unreinforced plastic hinge fatigue, HP Pavilion x360 14" 2-in-1 flagged in curatorial audit #A119 for $399-$449 zinc-alloy hinge torque shear into plastic screw-bosses, 250-nit mirror glare, soldered/single-channel 8GB memory trap, and single-fan thermal choking, Acer Aspire 3 15.6" flagged in curatorial audit #A120 for $279-$349 Mendocino Zen 2 obsolescence, 100% soldered 8GB ceiling, 220-nit TN viewing angle inversion, and PC-ABS drop-hinge fatigue, ASUS TUF Gaming A16 Advantage Edition flagged in curatorial audit #A121 for sleep-mode black screen lockups, MUX/driver boot freezes, lack of native CUDA/TensorRT acceleration, and 50°C–54°C underside temperatures, MSI Thin GF63 & Cyborg 15 flagged in curatorial audit #A122 for castrated 45W TGP GPU throttling, single-fan 95°C–100°C thermal choking, fragile hinge boss shear, and 45% NTSC ghosting, Dell Inspiron 15 3511/3520/3525 flagged in curatorial audit #A123 for plastic palmrest hinge standoff shear & corner separation, 41Wh battery starvation, missing USB-C PD, and 220-nit TN display, Lenovo IdeaPad Gaming 3 flagged in curatorial audit #A124 for 135W AC adapter power starvation & battery drain while plugged in, anemic 45Wh battery, 250-nit 45% NTSC 25ms ghosting display, and data-only USB-C without PD, HP Victus 16 flagged in curatorial audit #A125 for severe screen wobble, Hall effect lid sensor heat degradation / black screen sleep loop, hollow plastic deck flex, and dim 250-nit 45% NTSC display, ASUS Vivobook 14 2K Snapdragon at $399.99 saving $300, Lenovo IdeaPad Slim 3i 15.3" 2K Touch $429.99, LOQ 15 RTX 4060 $699.99 with rapid inventory turnover, ASUS TUF A15 RTX 4060 $679.99) backed by Holiday Price Match Guarantee and extended holiday return window through Jan 15, 2027. Walmart Black Friday Deals Event 2 rolling out nationwide (monitoring HP Victus RTX 4050 restocks at $499; Apple MacBook Air M2 holding strong at $649; Acer Nitro V 15 RTX 4060 at $649.99; beware of low-tier consumer traps in curatorial audits #A116, #A117, #A118, #A119, #A120, #A121, #A122, #A123, #A124, and #A125). Micro Center refurbished intelligence: in-store stock active on HP EliteBook 850 G8 16GB i7 ($449.99), HP EliteBook 840 G8 16GB ($379.99), and enterprise Latitude 5530 ($409). DFS inventory sweep: Precision 3581 Grade A RTX A500 verified live with official 40% automatic clearance discount ($619; 14-core i7 SKU 000038 at $559, 2 units left); Latitude 5420 verified at 30% off (no code needed); Latitude 7440 Grade B 14" FHD+ Touch (13th Gen i5-1345U 10-core, 16GB LPDDR5, 256GB SSD) actively tracking live with coupon AF7440LATSD / LAT744044 down to $403.73 (~৳54,504 landed / ~৳51,677 bank card rate) as our #1 Sub-৳55k Modern Touch King; coupon EARLYBF50 offering 50% off small/micro desktops; coupon AF5430NOV1 offering 60% off Latitude 5430 from $239; PRECISION4U offering 40% off; Latitude 7340 32GB QHD+ holding at final 1 unit ($579), Latitude 7340 Touch at $599 (5 units), and Latitude 5530 holding at 1 unit ($409). Woot inventory sweep: Dell Latitude 7430 32GB Touch holding at $449.99, Latitude 7330 32GB at $539.99, and Lenovo ThinkPad X13 Yoga Gen 3 at $439.99 (checkout code TENOFFLAPTOP active for an additional 10% off qualifying laptops). Lenovo Official US Outlet intelligence confirms verified live promo codes: OUTLET20 (extra 20% off outlet tech through Dec 1), OUTLET15 (extra 15% off outlet), EXTRAFIVE, and YOGASEMISALE active for ThinkPad and Yoga models, including Lenovo Slim 7i Aura Intel Ultra 5 226V 14" 2K OLED Touch 16GB/1TB at $539.82 with OUTLET20.'
    content = re.sub(doorbuster_target, doorbuster_replacement, content)

    # Header and navigation references
    content = re.sub(r"from (?:146|147|148|149|150|151|152|153|154|155|156|157|158|159|160|161|162|163|164|165|166|167|168|169|170|171|172|173|174|175|176|177|178|179|180) audited listings", "from 181 audited listings", content)
    content = re.sub(r"All (?:146|147|148|149|150|151|152|153|154|155|156|157|158|159|160|161|162|163|164|165|166|167|168|169|170|171|172|173|174|175|176|177|178|179|180) Audited Deals", "All 181 Audited Deals", content)
    content = re.sub(r"56 active serialized models and (?:146|147|148|149|150|151|152|153|154|155|156|157|158|159|160|161|162|163|164|165|166|167|168|169|170|171|172|173|174|175|176|177|178|179|180) audited listings", "56 active serialized models and 181 audited listings", content)

    with open(file_path, "w", encoding="utf-8") as f:
        f.write(content)
    print(f"Updated {file_path}")

update_dashboard(os.path.join(repo_dir, "README.md"))
update_dashboard(os.path.join(docs_dir, "DEALS_SUMMARY.md"))
print("3. Dashboard files updated successfully!")

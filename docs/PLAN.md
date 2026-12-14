# Vernon Midwifery Handouts: Plan

Last updated: 2026-12-14

## 1. Problem

Vernon Midwifery clients, their partners and support people get handouts as PDFs by email or on paper. PDFs are hard to read on a phone, paper gets lost, and when someone needs information fast they have to dig through old emails.

This app replaces the PDFs with one set of phone-friendly pages that work offline. Clients can install it like an app, open it from a link, or scan a QR code or NFC tag in the clinic. Midwives in the practice use the same pages to share handouts.

The app gives general education only. It never replaces a conversation with the client's own midwife or provider, and every page says so.

### Medical device boundary

The app must stay general health information, not software as a medical device (SaMD).

- Same content for every reader. No symptom checkers, calculators, triage or personalized advice.
- Describe it as "client education." Never use "assess," "diagnose" or "decide" in the app name, description, manifest or pages.
- Anything interactive gets reviewed against Health Canada SaMD guidance before it's built. Calculators stay in RM-Tools.

### Disclaimer

Short version, at the bottom of every page:

> This information is for general education. It is not medical advice and does not replace care from your midwife or other health care provider. If you have questions or concerns, or something here doesn't match what you've been told, contact your midwife. **In an emergency, call 911.**

The About page carries the longer version plus practice contact info.

## 2. Users and user stories

**Users:** clients, partners and support people, midwives in the practice.

**Clients and support people**
1. As a client, I want to find "when to call the midwife" for my stage of pregnancy in under 10 seconds.
2. As a client with poor cell service, I want handouts I've opened before to work offline.
3. As a client, I want to install the app on my home screen so I don't need to find the link again.
4. As a partner, I want to open a handout from a forwarded link, with no login.
5. As a client in the waiting room, I want to scan a QR code or tap an NFC tag and go straight to that handout.
6. As any reader, I want large text and clear headings I can skim while stressed or tired.
7. As a client, I want to choose whether I browse by my visit or by topic.

**Midwives**
8. As a midwife, I want to text a client one link for their visit or one specific handout.
9. As the practice owner, I want to update a handout by editing one file and see it live within minutes.
10. As the practice owner, I want each handout to show a "last reviewed" date so I know what's due for review.

**Later**
11. As a client whose first language isn't English, I want to read a handout in my language and switch to English to check a word with my midwife.

## 3. Scope

### v1.0 (launch)
- [ ] Home page with a **By visit / By topic** toggle. The choice is remembered on that device and can be set by link (e.g. `?view=visit`)
- [ ] Topic pages and visit pages (one per visit, listing that visit's handouts)
- [ ] Search
- [ ] Handout page template: title, "last reviewed" date, content, "When to call your midwife" box, disclaimer
- [ ] Link cards for publisher handouts (title, publisher, one-line summary, link)
- [ ] "When to call" page combining the warning signs from every handout, sorted by stage
- [ ] About page with full disclaimer and contact info
- [ ] Works offline, installable (PWA)
- [ ] Short URLs per handout and per visit, for texting, QR codes and NFC tags
- [ ] Built for translation from day one: language folders, interface strings file, Noto Sans fonts, right-to-left-ready CSS
- [ ] v1 content migrated and reviewed (see Content inventory)

### v1.x
- [ ] Print-friendly layout (app fully replaces PDFs)
- [ ] Printable QR code sheet per handout and per visit
- [ ] "Due for review" list built from "last reviewed" dates

### v2: Translations
- [ ] Language switcher with English fallback and an "older version" flag on outdated translations
- [ ] French and German first
- [ ] Arabic (right to left)
- [ ] Punjabi or other languages, based on intake data
- [ ] Plautdietsch audio versions, if clients want them
- [ ] Add "preferred language for written information" to the intake form (do this early, it's free)

### Out of scope (on purpose)
- Logins, accounts, or anything storing client data
- Symptom checkers, calculators, personalized advice
- Analytics that track individual readers
- Copies of other publishers' handouts (link to them instead)

## 4. Content map

### Topics

| Topic | Covers |
|---|---|
| Welcome & your care | Welcome, how care works, when to page, emergency procedures, admin |
| Pregnancy health | Nutrition, food safety, nausea, discomforts, headaches, itching, yeast, veins, carpal tunnel, fetal movement |
| Tests & screening | Prenatal screening, ultrasound, GBS, gestational diabetes, Rh-negative, iron, choroid plexus cyst |
| Vaccines | Pertussis, flu/COVID, baby's immunizations (BC) |
| Planning your birth | Home birth, water birth, birth plan, supply list, VBAC, third stage, past due date |
| Labour | Early labour coping, positions and movement, ruptured membranes, birth before arrival |
| After birth: you | Discharge packet, afterpains, C-section aftercare, bleeding and PPH recovery, pelvic floor, exercise, mental health |
| After birth: baby | Day one, feeding, colostrum, normal behaviour, fussy baby, PURPLE crying, tongue tie, vitamins D and K, eye ointment, hearing screen |
| Resources | Vernon and BC directory, EI benefits, car seat safety |

### Visits

First visit · 15 wk · 20 wk · 25 wk · 28 wk · 31 wk · 34 wk · 36 wk · 37 wk · 38 wk · 39 wk · 40 wk · 41 wk · Just after birth · 3 wk postpartum · 6 wk discharge

Topic-only (no visit, shared as needed): Rh-negative, VBAC.

## 5. Content inventory

**Actions**
- **Keep:** ready as-is, convert to app format
- **Edit:** rebrand MOMH to Vernon Midwifery, update Alberta to BC, remove flagged content
- **Rewrite:** needs substantial new content
- **Merge:** fold into another handout
- **Link:** publisher's handout. Link to the current version (BC version where one exists). Do not copy.
- **Check:** source or content unclear. Ashley to confirm.
- **Drop:** not going in the app

### Your own: discharge packet (source: `build_discharge_packet.py`)

| Handout | Action | Topic | Visit |
|---|---|---|---|
| Your care after discharge | Keep | After birth: you | 6 wk |
| Postpartum warning signs | Keep | After birth: you | Just after birth |
| Your mental health | Keep | After birth: you | 3 wk |
| Contraception after baby | Keep | After birth: you | 6 wk |
| Pelvic floor and recovery | Keep | After birth: you | 6 wk |
| Feeding your baby | Keep | After birth: baby | Just after birth |
| Your baby's health and immunizations | Keep | After birth: baby | 3 wk |
| Vernon and BC resource directory | Keep | Resources | First visit |

Visit assignments for these are a first guess. Confirm.

### Your own: MOMH handouts (source: `1 - Handouts/Word Docs`)

| Handout | Action | Notes | Topic | Visit |
|---|---|---|---|---|
| Welcome Letter | Rewrite | Vernon Midwifery version (PDF only, no Word file) | Welcome | First visit |
| Client Handbook | Rewrite | Replace with current VM handbook (`Handbook.odt`?). Update "traditionally holistic" intro. Add a note that "breastfeeding" in our documents is shorthand for breast/chestfeeding | Welcome | First visit |
| When to Page | Edit | VM paging process. Feeds the "When to call" page | Welcome | First visit, 36 wk |
| Emergency Procedures | Edit | | Welcome | 36 wk |
| Nutrition in Pregnancy | Edit | | Pregnancy health | First visit |
| Nausea and Vomiting (NVPMOMH) | Edit | Review acupuncture and herbal mentions. Compare with newer `Nausea and Vomiting in Pregnancy.pdf` | Pregnancy health | First visit |
| Yeast in Pregnancy | Rewrite | **Safety:** remove boric acid and vaginal garlic. Remove grapefruit seed extract, tea tree oil | Pregnancy health | First visit |
| Gestational Diabetes | Edit | Alberta to BC | Tests | 25 wk |
| GBS | Edit | 6 Alberta/AHS/Calgary references | Tests | 36 wk |
| Birth Plan | Edit | | Planning | 31 wk |
| Birth Supply List | Edit | | Planning | 31 wk |
| Ready to Have a Baby Checklist | Edit | Remove calendula tincture | Planning | 34 wk |
| Third Stage Management | Edit | | Planning | 34 wk |
| Early Labour Coping | Edit | **Safety:** remove homeopathic caulophyllum dosing. Add hydration line from Labourade | Labour | 37 wk |
| Unexpected Home Birth | Edit | | Labour | 37 wk |
| C-Section Aftercare | Edit | | After birth: you | 36 wk |
| Day One Postpartum | Edit | Remove MagPhos and catnip tea. Absorbs Afterpains | After birth: you | Just after birth |
| Afterpains Remedies | Merge | Into Day One Postpartum. Keep heat, acetaminophen, ibuprofen only | | |
| Mastitis and Blocked Ducts | Edit | Remove lecithin | After birth: you | Just after birth |
| APNO | Edit | | After birth: you | Just after birth |
| Collecting Colostrum | Edit | | After birth: baby | 37 wk |
| Day One With Your Newborn | Edit | | After birth: baby | Just after birth |
| Colic | Edit | | After birth: baby | Just after birth |
| 24-Hour Cure | Merge | Into Feeding your baby as a rest and skin-to-skin tip | | |
| New Baby Letter | Edit | Alberta to BC | After birth: baby | Just after birth |
| Labourade | Drop | One hydration line moves to Early Labour Coping | | |
| Lecithin | Drop | | | |

### New handouts to write

| Handout | Notes | Topic | Visit |
|---|---|---|---|
| Moving and changing positions in labour | Comfort and coping framing. Honest about evidence. Link cards to Miles Circuit and Spinning Babies | Labour | 34 wk |
| When to call | Built from every handout's warning signs | Welcome | Linked from home page |
| About | Full disclaimer, contact, what the app is and isn't | | |

### Publisher handouts (link out)

| File | Action | Notes | Topic | Visit |
|---|---|---|---|---|
| AHS_Constipation | Link | Find BC equivalent | Pregnancy health | First visit |
| CanadaFoodGuide | Link | | Pregnancy health | First visit |
| SafeFoodHandling | Link | | Pregnancy health | First visit |
| RCOGBMIHandout | Link | | Pregnancy health | First visit |
| Prenatal_Screening_Options_New | Check | Has a Word file, may be yours. If publisher's, link | Tests | First visit |
| Colds_and_Flu_New | Check / Rewrite | Elderberry, Traumeel, essential oils, AHS reference | Pregnancy health | First visit |
| Headaches_In_Pregnancy_New | Check | Mentions acupuncture, chiropractic | Pregnancy health | First visit |
| Tips_to_Relieve_Itching_New | Check | | Pregnancy health | First visit |
| DiscomfortsOfPregnancy | Rewrite | 7 homeopathic mentions, Arnica, Traumeel, evening primrose, raspberry leaf, chiropractic | Pregnancy health | First visit |
| COVID19_Vaccine_Perinatal | Link | Replace with current ImmunizeBC page | Vaccines | 15 wk |
| Pregnancy_in_Rh-negative_women | Link | Duplicate in RhNeg folder | Tests | 15 wk, Rh-neg |
| WinRho | Link | | Tests | Rh-neg |
| Choroid_Plexus_Cyst_New | Check | | Tests | 20 wk |
| PertussisVaccinePregnancy | Link | ImmunizeBC | Vaccines | 25 wk |
| CAMPositionStmtHomeBirth | Link | | Planning | 28 wk |
| HomeBirthFacts | Link | | Planning | 28 wk |
| WaterBirth | Link | | Planning | 28 wk |
| CarpalTunnel | Link | | Pregnancy health | 28 wk |
| vulvar_varicosities | Link | | Pregnancy health | 28 wk |
| Fetal_Movement_New | Check | | Pregnancy health | 28 wk |
| Varicose Veins in Pregnancy | Check | Recent file | Pregnancy health | |
| Nausea and Vomiting in Pregnancy | Check | Recent file. May replace NVPMOMH | Pregnancy health | First visit |
| Prenatal_Ultrasound_Safety_Handout | Link | | Tests | |
| Patient_information_for_iron_infusion | Link | | Tests | |
| MilesCircuit | Link | Link from positions handout | Labour | 34 wk |
| PROM_Handout_AOM | Link | | Labour | 37 wk |
| WIH_AHE_Patient_Brochure_Final | Check | | | 37 wk |
| BirthBeforeArrival | Check | | Labour | 37 wk |
| Information_on_Vitamin_K_New | Check / Link | | After birth: baby | 38 wk |
| Information_on_Newborn_Eye_Medication_New | Check / Link | | After birth: baby | 38 wk |
| LetBabySetDeliveryDate | Check | Scanned image, text unreadable | Planning | 39 wk |
| In-due-time-pregnancy-beyond-40 | Link | Pick one past-dates resource, ideally BC | Planning | 40 wk |
| KT-When-your-pregnancy-goes-past-your-due-date | Link | Consolidate with above | Planning | 40 wk |
| PostDates | Link | Consolidate with above | Planning | 40 wk |
| Post_Term_Pregnancy | Link | Consolidate with above | Planning | 41 wk |
| GuidelinesNursing | Link | | After birth: baby | 38 wk, Just after birth |
| CalmingFussyBaby | Link | | After birth: baby | 38 wk, Just after birth |
| NormalNewbornBehaviour | Link | | After birth: baby | 38 wk, Just after birth |
| FeedingRecord | Check | Printable log. Maybe v1.x print feature | After birth: baby | Just after birth |
| BabyVitaminD / VitaminD | Link | Duplicate. Keep one | After birth: baby | Just after birth |
| DoesBabyHaveTongueTie / TongueTie | Link | Duplicate. Keep one | After birth: baby | Just after birth |
| HearingScreen / HearingScreening | Link | Duplicate. Use BC Early Hearing Program | After birth: baby | Just after birth |
| How_to_Clean_Sanitize_and_Store_Infant_Feeding_Items (CDC) | Link | | After birth: baby | Just after birth |
| LifeAfterPPH | Link | | After birth: you | Just after birth |
| PostpartumThoughts | Link | | After birth: you | Just after birth |
| ImmunizationScheduleAlberta | Link | Replace with BC schedule | Vaccines | 3 wk |
| ParentsGuideVaccination | Link | | Vaccines | 3 wk |
| PURPLE-handout | Link | | After birth: baby | 3 wk |
| Pelvic_Floor_Handout | Link | Overlaps your discharge handout | After birth: you | 6 wk |
| Safe_Return_To_Exercise_Postpartum | Link | | After birth: you | 6 wk |
| Thinking-about-VBAC / VBACfromAHS | Link | Replace AHS with BC resource | Planning | VBAC |
| EI Maternity and Parental Benefits in BC | Link | | Resources | |
| skw-gm_basic_car_seat_safety | Link | | Resources | |
| 826034.pdf | Check | Unknown | | |
| PPInstructions | Check | Possibly your postpartum instructions | | |
| Handbook.odt | Check | Possibly current VM handbook | | |

### Not handouts (stay out of the app)

EpicSmartPhraseTemplates.odt, MOMH-Letterhead1.docx, ConsentIronInfusion.pdf, BBA.jpg, Untitled.png, `Word Docs/Old/`, `Word Docs.zip`, `Finished/10 - 38wk Visit/Early Days/` (copies of Just After Birth files)

## 6. Open questions

- Visit assignments for the discharge packet handouts
- Handouts marked **Check**
- Which past-dates resource to keep
- Whether Plautdietsch-speaking clients would read written German instead
- Translator quotes for French and German (send one finished handout as a sample)

## 7. Content gaps

Topics not covered by any existing handout. Found by comparing the inventory against a typical BC midwifery course of care.

**Actions:** **Write** = Vernon Midwifery handout (practice-specific or no good BC source). **Link** = find the best current BC source (HealthLinkBC, Perinatal Services BC, ImmunizeBC, Baby's Best Chance) and add a link card. **Link + summary** = link card plus a short "when to call" box written by us.

### v1: safety gaps (needed before launch)

| Topic | Action | Category | Visit | Notes |
|---|---|---|---|---|
| Safe sleep | Link + summary | After birth: baby | 38 wk, Just after birth | Highest priority gap |
| Newborn jaundice | Link + summary | After birth: baby | Just after birth | Include when to call. Feeds the "When to call" page |
| Preeclampsia and high blood pressure | Link + summary | Pregnancy health | 28 wk | Warning signs. Feeds the "When to call" page |
| Bleeding in pregnancy and early pregnancy loss | Link + summary | Pregnancy health | First visit | First-trimester warning signs and support resources |
| Newborn blood spot screening | Link | After birth: baby | 38 wk, Just after birth | BC Newborn Screening Program |
| Hospital birth at VJH | Write | Planning your birth | 36 wk | What to bring, where to go, what happens on arrival |
| Induction of labour | Write | Labour | 39 wk, 40 wk | Methods, what to expect, timing. Practice-specific |
| How care works | Write | Welcome & your care | First visit | Consults, transfer of care, on-call coverage. Check what the handbook already covers first |

### Later (v1.x or after)

| Topic | Action | Category | Visit | Notes |
|---|---|---|---|---|
| Pain relief options in labour | Link + summary | Labour | 34 wk | Epidural, nitrous, opioids, non-drug options side by side |
| Breech and ECV | Link | Labour | 36 wk | |
| Exercise in pregnancy | Link | Pregnancy health | First visit | |
| Alcohol, cannabis, smoking and other substances | Link | Pregnancy health | First visit | Non-judgmental tone |
| Medications in pregnancy | Link | Pregnancy health | First visit | Generally safe over-the-counter options |
| Iron and anemia | Link + summary | Tests & screening | 28 wk | Diet and oral iron before infusion |
| Travel in pregnancy | Link | Pregnancy health | 20 wk | |
| Formula feeding | Link | After birth: baby | 37 wk | Safe preparation and amounts. Equal-quality info to breastfeeding |
| Pumping, milk storage and paced bottle feeding | Link | After birth: baby | 37 wk | |
| Newborn care basics | Write or Link | After birth: baby | Just after birth | Cord care, bathing, diaper counts. May merge with Day One With Your Newborn |
| Perineal care, hemorrhoids and constipation after birth | Link + summary | After birth: you | Just after birth | |
| Circumcision | Link | After birth: baby | 38 wk | Neutral, evidence-based. Canadian Paediatric Society |
| RSV protection for babies | Link | Vaccines | 28 wk, Just after birth | Check ImmunizeBC for the current BC program before writing anything |

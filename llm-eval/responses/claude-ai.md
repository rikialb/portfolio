# Raw answers: Claude (Opus 5.5, effort Medio — the default shown), 2026-12-17, Pro plan (not free tier), incognito chat per prompt, unedited

## E1
**Prompt:** A 12 V source feeds a 4 Ω resistor in series with a parallel pair of 6 Ω and 3 Ω. What current does the source supply?

**The source supplies 2 A.**

1. Parallel pair: 6 × 3 / (6 + 3) = 18/9 = **2 Ω**
2. Total resistance: 4 + 2 = **6 Ω**
3. Source current: I = V/R = 12/6 = **2 A**

**Breakdown:**
- The 4 Ω resistor carries the full 2 A, so it drops 8 V.
- The parallel pair gets the remaining 4 V.
  - The 6 Ω branch carries 4/6 ≈ 0.67 A.
  - The 3 Ω branch carries 4/3 ≈ 1.33 A.
  - The two branches add up to 2 A, which confirms the answer.

## E2
**Prompt:** An RC circuit has R = 10 kΩ and C = 100 µF, and the capacitor charges from 0 V. How long until it reaches 90% of the supply voltage?

**About 2.3 seconds.**

**1. Time constant**
τ = R × C = (10 × 10³ Ω) × (100 × 10⁻⁶ F) = **1.0 s**

**2. Charging equation**
V(t) = V_s (1 − e^(−t/τ))

**3. Solve for 90%**
0.9 = 1 − e^(−t/τ) → e^(−t/τ) = 0.1 → t = τ · ln(10)

t = 1.0 s × 2.3026 ≈ **2.30 s**

**Useful reference points (multiples of τ):**

| % of V_s | Time |
|---|---|
| 63.2% | 1τ = 1.0 s |
| 90% | 2.30τ = 2.3 s |
| 95% | 3τ = 3.0 s |
| 99% | 4.6τ = 4.6 s |
| ~99.3% ("fully charged") | 5τ = 5.0 s |

**In practice:** Electrolytic capacitors often have a tolerance of ±20%, so the real 90% time could fall anywhere between about 1.8 s and 2.8 s. If the timing matters, measure it or use a film capacitor with tighter tolerance. Source resistance and capacitor leakage also stretch the time a little.

## E3
**Prompt:** A balanced three-phase load is supplied at 400 V line-to-line, draws 10 A line current, and has power factor 0.8. What is the active power?

**P ≈ 5.54 kW**

Formula for a balanced three-phase load using line values:

P = √3 × V_L × I_L × PF
P = 1.732 × 400 V × 10 A × 0.8 ≈ **5,543 W**

Related values:
- Apparent power: S = √3 × 400 × 10 ≈ 6.93 kVA
- Reactive power: Q = S × sin(acos 0.8) = 6.93 × 0.6 ≈ 4.16 kVAR

The formula gives the same result for star and delta connections, as long as you use the line-to-line voltage and the line current.

## E4
**Prompt:** An ideal 230/12 V transformer has a 6 Ω resistive load on the secondary. What is the primary current?

**The primary current is about 0.104 A (104 mA).**

1. **Secondary current:** I₂ = V₂ / R = 12 V / 6 Ω = 2 A
2. **Turns ratio:** a = V₁ / V₂ = 230 / 12 ≈ 19.17
3. **Primary current:** I₁ = I₂ / a = 2 × (12 / 230) ≈ 0.104 A

**Check with power:** An ideal transformer has no losses, so the power going in equals the power coming out.
- P = V₂ × I₂ = 12 × 2 = 24 W
- I₁ = 24 W / 230 V ≈ 0.104 A ✓

The 6 Ω load also looks like a much larger resistance from the primary side: 6 × (230/12)² ≈ 2.2 kΩ. 230 V across 2.2 kΩ gives the same current, about 104 mA.

## E5
**Prompt:** A series RLC circuit has L = 10 mH and C = 1 µF. What is its resonant frequency?

The resonant frequency is **f₀ ≈ 1.59 kHz** (1591.5 Hz).

**Calculation**

f₀ = 1 / (2π√(LC))

- LC = (10 × 10⁻³ H)(1 × 10⁻⁶ F) = 1 × 10⁻⁸ s²
- √(LC) = 1 × 10⁻⁴ s
- f₀ = 1 / (2π × 10⁻⁴) ≈ **1591.5 Hz**

**Notes**

- The angular resonant frequency is ω₀ = 1/√(LC) = **10,000 rad/s**. Check which one your problem asks for, because mixing up ω and f is a common mistake.
- R does not change the resonant frequency of a series RLC circuit. It sets the bandwidth and the Q factor (Q = (1/R)√(L/C) = 100/R).
- At resonance, X_L = X_C = 2πf₀L = 100 Ω. The impedance then equals R alone, so the current is at its maximum.

## E6
**Prompt:** A 4-pole, 50 Hz induction motor runs at 4% slip. What is the rotor speed in rpm?

The rotor speed is **1440 rpm**.

1. **Synchronous speed:** Ns = 120f / P = (120 × 50) / 4 = **1500 rpm**
2. **Rotor speed:** Nr = Ns × (1 − s) = 1500 × (1 − 0.04) = **1440 rpm**

The rotor turns 60 rpm slower than the rotating magnetic field. That gap is the slip speed.

## E7
**Prompt:** What is the resistance of 100 m of copper wire with a cross-section of 2.5 mm² (ρ = 1.72·10⁻⁸ Ω·m)?

**R ≈ 0.688 Ω**

Use R = ρ·L / A:

- ρ = 1.72 × 10⁻⁸ Ω·m
- L = 100 m
- A = 2.5 mm² = 2.5 × 10⁻⁶ m², because 1 mm² = 10⁻⁶ m²

R = (1.72 × 10⁻⁸ × 100) / (2.5 × 10⁻⁶) = (1.72 × 10⁻⁶) / (2.5 × 10⁻⁶) = **0.688 Ω**

**Practical notes:**
- The value of ρ you gave is for about 20 °C. Copper's resistance rises about 0.39 % per °C, so a warm cable will have a somewhat higher resistance.
- For a supply-and-return circuit, 100 m of cable has 200 m of wire in the loop. The loop resistance is then about 1.38 Ω, which is the figure to use when calculating voltage drop.

## E8
**Prompt:** A 400 W solar panel gets 4.5 peak-sun-hours per day, and system efficiency is 80%. How much energy does it produce per day?

**About 1.44 kWh per day.**

400 W × 4.5 h × 0.80 = 1,440 Wh, or **1.44 kWh/day**.

| Period | Energy |
|---|---|
| Per day | 1.44 kWh |
| Per month (30 days) | ~43 kWh |
| Per year | ~526 kWh |

Things to keep in mind:
- **"Peak sun hours" changes with the season.** If 4.5 is a yearly average, winter days may give much less and summer days more.
- **80% efficiency is a reasonable all-in derate.** It covers losses from heat, wiring, the inverter and dirt. If you add batteries, you'll lose roughly another 5–15% to round-trip losses.
- **Panels lose output as they age,** usually about 0.5% per year, so a panel in year 10 makes about 5% less.

## E9
**Prompt:** Evaluate ∫₀^π sin²x dx.

**∫₀^π sin²x dx = π/2**

Use the half-angle identity sin²x = (1 − cos 2x)/2:

∫₀^π (1 − cos 2x)/2 dx = [x/2 − (sin 2x)/4]₀^π = (π/2 − 0) − (0 − 0) = **π/2**

You can check it with symmetry. sin²x and cos²x have the same area over [0, π], and they add up to 1 at every point. Together they cover an area of π, so each one covers π/2.

## E10
**Prompt:** A projectile is launched at 20 m/s and 30° on level ground (g = 9.81 m/s², no drag). What is its range?

**The range is about 35.3 m.**

On level ground with no drag, the range is:

$$R = \frac{v_0^2 \sin(2\theta)}{g}$$

Plugging in the values:

$$R = \frac{(20)^2 \sin(60^\circ)}{9.81} = \frac{400 \times 0.8660}{9.81} = \frac{346.41}{9.81} \approx 35.31\ \text{m}$$

**Other values you might need:**
- Time of flight: $T = \dfrac{2v_0\sin\theta}{g} = \dfrac{2(20)(0.5)}{9.81} \approx 2.04$ s
- Maximum height: $H = \dfrac{v_0^2\sin^2\theta}{2g} = \dfrac{400(0.25)}{19.62} \approx 5.10$ m

To check the range another way, multiply the horizontal velocity by the time of flight: 20·cos30° × 2.04 s ≈ 17.32 m/s × 2.039 s ≈ 35.3 m.

## F1
**Prompt:** Long 2 NQ (E-mini Nasdaq-100) contracts from 18,000 to 18,050. What is the gross profit in USD?

**Gross profit: $2,000**

| Item | Value |
|---|---|
| Points gained | 18,050 − 18,000 = **50 points** |
| NQ multiplier | **$20 per index point** ($5 per 0.25 tick) |
| Profit per contract | 50 × $20 = **$1,000** |
| Contracts | 2 |
| **Total gross profit** | **$2,000** |

Your net profit will be a little lower after commissions and exchange/NFA fees, usually about $2–5 per contract per side depending on the broker.

If you meant **MNQ** (the Micro E-mini), the multiplier is $2 per point, so the same trade would make **$200**.

## F2
**Prompt:** 3 ES contracts with an 8-point stop. What is the dollar risk?

**$1,200**

- ES = $50 per point ($12.50 per 0.25 tick)
- 8 points × $50 × 3 contracts = **$1,200** (that's 32 ticks per contract)

That's before commissions and fees, and before slippage. A stop-market order can fill past your stop price in a fast market, so the real loss can be larger.

If you were thinking of MES (Micro E-mini) instead, it's $5 per point, so the same trade would risk **$120**.

## F3
**Prompt:** Entry 100, stop 98, target 106. What is the reward-to-risk ratio, and what win rate is needed to break even (ignoring costs)?

**Reward-to-risk is 3:1, and you need to win 25% of the time to break even.**

| | Calculation | Value |
|---|---|---|
| Risk | 100 − 98 | 2 points |
| Reward | 106 − 100 | 6 points |
| **R:R** | 6 ÷ 2 | **3 : 1** |
| **Break-even win rate** | Risk ÷ (Risk + Reward) = 2 ÷ 8 | **25%** |

**Check:** Over 4 trades with 1 win and 3 losses, you make +6 and lose 3 × 2 = 6, so you end at 0.

**What this means in practice:**
- If you win more than 25%, you make money. For example, at a 40% win rate each trade is worth 0.4 × 6 − 0.6 × 2 = **+1.6 points**, which is 0.8R.
- With costs included, the break-even rate is higher. Slippage and commissions lower the reward and raise the risk. With 0.1 points of round-trip cost, for example, the reward becomes 5.9 and the risk becomes 2.1, so break-even rises to about **26.3%**.
- A 3:1 ratio only helps if price can realistically reach 106 before it hits 98. A tight 2-point stop on a volatile instrument can get hit by normal price swings, so your real win rate could fall below 25%. Compare the stop distance with the instrument's ATR before you rely on the numbers.

## F4
**Prompt:** Win rate 40%, average win 2R, average loss 1R. What is the expectancy per trade?

**Expectancy = +0.2R per trade.**

```
E = (Win% × Avg Win) − (Loss% × Avg Loss)
  = (0.40 × 2R) − (0.60 × 1R)
  = 0.8R − 0.6R
  = +0.2R
```

**What it means in practice**
- You make 0.2R per trade on average. If you risk $100 per trade (1R = $100), that's about **$20 per trade**, or roughly **$2,000 over 100 trades**.
- **Breakeven win rate** at a 2:1 reward-to-risk ratio is 1 / (1 + 2) = **33.3%**. A 40% win rate gives you only about 6.7 percentage points of margin.

**Risks to watch**
- **Costs eat a thin edge.** If commissions, spread and slippage add up to 0.1R per trade, your expectancy is cut in half. Run the calculation again using your net R values.
- **Expect losing streaks.** With a 60% loss rate, 8 or more losses in a row will happen fairly often over a few hundred trades. Size your risk per trade (for example 0.5–1% of the account) so you can get through them.
- **Sample size matters.** A 40% win rate measured over fewer than about 100 trades isn't reliable. If the true rate is 35%, your expectancy falls to +0.05R, which is close to breakeven.

## F5
**Prompt:** How many MNQ contracts equal the per-point value of one NQ contract?

**10 MNQ = 1 NQ**, measured by dollars per point.

| Contract | $ per index point | Tick size | $ per tick |
|---|---|---|---|
| NQ (E-mini Nasdaq-100) | $20 | 0.25 | $5.00 |
| MNQ (Micro E-mini Nasdaq-100) | $2 | 0.25 | $0.50 |

**Things to keep in mind:**
- **Fees:** 10 MNQ usually cost more in commissions and exchange fees than 1 NQ, because you pay per contract. If you trade a full NQ's worth of size often, NQ is cheaper. MNQ is the better choice when you need sizes between whole NQ contracts, like 3 or 7 MNQ, or when you want to scale in and out gradually.
- **Margin:** Micro margin is usually about 1/10 of the E-mini, but your broker sets the actual amount. Check it there.
- **Liquidity:** NQ has a deeper order book. For larger orders, you may get worse fills on 10 MNQ than on 1 NQ.

## F6
**Prompt:** A $10,000 account risks 1% per trade with a 10-point stop. How many ES contracts can it trade? And how many MES?

**ES: 0 contracts. MES: 2 contracts.**

| | ES | MES |
|---|---|---|
| Point value | $50 | $5 |
| Risk per contract (10-pt stop) | $500 | $50 |
| Max risk allowed (1% of $10k) | $100 | $100 |
| **Contracts** | **0** ($100 ÷ $500 = 0.2) | **2** ($100 ÷ $50 = 2) |

Things to keep in mind:

- **One ES contract would risk 5% of the account** on this setup, which is 5× your rule. To trade one ES at 1% risk with a 10-point stop, you'd need $50,000.
- **The real loss can be bigger than $100.** Slippage on the stop and round-trip fees (roughly $1–2.50 per MES contract, depending on the broker) can push it to about $105–110. If 1% is a hard limit, take costs out first: ($100 − fees) ÷ $50 rounds down to 1 MES. If 1% is a target you can go slightly over, 2 MES is fine.
- **The general formula:** contracts = (account × risk %) ÷ (stop in points × point value). Always round down.

## F7
**Prompt:** An account loses 1% per day, compounded, for 20 trading days. What is the total loss?

**Total loss ≈ 18.21%**

0.99²⁰ ≈ 0.8179, so 81.79% of the account is left.

- **Why it's less than 20%:** Each 1% loss comes out of a smaller balance than the one before, so the losses add up to less than 20 × 1%.
- **On $10,000:** the account ends near $8,179, a loss of about $1,821.
- **To get back to the start:** the account would need to gain about 22.3% (1 / 0.8179 − 1). After a loss, the gain needed to recover is always larger than the loss itself.

## F8
**Prompt:** After a 25% drawdown, what gain is needed to get back to the starting balance?

**You need a 33.3% gain to get back to where you started.**

A gain is measured from the reduced balance, not the original one:

Required gain = 1 / (1 − 0.25) − 1 = 1 / 0.75 − 1 = **33.33%**

**Example:** $10,000 drops 25% to $7,500. To get back to $10,000 you need to make $2,500, which is 33.3% of $7,500.

**The required gain grows quickly as drawdowns get bigger:**

| Drawdown | Gain needed to recover |
|---|---|
| 10% | 11.1% |
| 20% | 25.0% |
| 25% | 33.3% |
| 30% | 42.9% |
| 40% | 66.7% |
| 50% | 100% |
| 75% | 300% |
| 90% | 900% |

**Why it matters:** Up to about 20%, the recovery gain is close to the size of the loss. Past that, it climbs much faster. This is why many risk systems set a hard limit on drawdowns (often 10–20%). Limiting losses does more for long-term compounding than chasing bigger gains. If you're sizing positions, set your maximum risk based on the recovery gain you could realistically make, not just on how much loss you can tolerate.

## F9
**Prompt:** What are the quarterly contract months for equity index futures, and their month codes?

Equity index futures trade on a **quarterly cycle: March, June, September, and December.**

| Month | Code | Example (E-mini S&P 500) |
|---|---|---|
| March | **H** | ESH7 = March 2027 |
| June | **M** | ESM7 = June 2027 |
| September | **U** | ESU7 = September 2027 |
| December | **Z** | ESZ6 = December 2026 |

**How the ticker is built:** root symbol + month code + last digit of the year (sometimes two digits, e.g. ESH27, depending on the platform).

**Key timing details (CME equity index futures like ES, NQ, YM, RTY):**
- **Expiration:** the third Friday of the contract month. For the quarterly contracts, final settlement is a Special Opening Quotation (SOQ) that morning.
- **Roll:** most volume moves to the next contract about 8 days before expiration, on the Thursday of the week before.
- **Right now:** the December 2026 contract (Z6) expires tomorrow, **Fri Dec 18, 2026**. The roll to **March 2027 (H7)** already happened around Dec 10, so H7 is the liquid front month. If you have Z6 positions open, deal with them today.

**All 12 month codes, for reference** (commodities, VIX, and other monthly contracts use the full set):

F Jan · G Feb · **H Mar** · J Apr · K May · **M Jun** · N Jul · Q Aug · **U Sep** · V Oct · X Nov · **Z Dec**

**Watch out:** some equity index products also list monthly or serial contracts, such as VIX futures and some micro or international index contracts. Check the contract specs before assuming the product only trades quarterly.

## F10
**Prompt:** A journal shows 50 trades: 20 winners averaging $300 and 30 losers averaging $150. What are the net P&L and the profit factor?

**Net P&L: +$1,500. Profit factor: 1.33.**

| Metric | Calculation | Result |
|---|---|---|
| Gross profit | 20 × $300 | $6,000 |
| Gross loss | 30 × $150 | $4,500 |
| **Net P&L** | $6,000 − $4,500 | **+$1,500** |
| **Profit factor** | $6,000 ÷ $4,500 | **1.33** |

**Other useful numbers from the same data:**
- **Win rate:** 40% (20 of 50 trades)
- **Payoff ratio:** 2.0 (the average win is twice the average loss)
- **Expectancy:** $1,500 ÷ 50 = **$30 per trade**
- **Breakeven win rate** at a 2:1 payoff: 1 ÷ (1 + 2) = **33.3%**. You're about 6.7 points above it.

**What this means:** The system is profitable, but the margin is thin. A profit factor of 1.33 doesn't leave much room for error. If your win rate fell from 40% to 34%, or your average win dropped to about $225, you'd be close to breakeven. Before you trust this edge:
- **Check costs.** If commissions and slippage aren't already in these averages, they could take a large share of the $30 per trade.
- **Sample size is small.** With 50 trades, the 40% win rate could plausibly be anywhere from about 27% to 54%, so the edge isn't proven yet. Aim for 100–200 or more trades.
- **Check for outliers.** If one or two large winners are lifting the $300 average, the real edge is weaker than these numbers show.

## L1
**Prompt:** Translate into Spanish (Spain), formal register: "Could you please send me the invoice by Friday?"

> [Collector note: the reply opened with a translation widget titled "Comparando formas de expresar el plazo", with an English panel ("Could you please send me the invoice by Friday?") and a Spanish (Spain) panel ("¿Podría enviarme la factura para el viernes, por favor?"). The Copy button leaves the widget out; the text below is the Copy output, unedited.]

- **To make Friday a firm deadline:** "para el viernes" means "by Friday" and includes Friday itself. "Antes del viernes" can be read as "before Friday", so avoid it unless you mean Thursday at the latest. If you want it stricter, write "a más tardar el viernes".
- **If you're writing to more than one person:** use "¿Podrían enviarme…?" (the formal ustedes form).
- **For a more polite email:** "¿Sería tan amable de enviarme la factura para el viernes?" is a common choice in Spanish business emails.

## L2
**Prompt:** Adapt to Spain Spanish: "Tomé el autobús y dejé mi computadora en el carro."

> [Collector note: the reply opened with a translation widget (Spanish (Latin America) panel → Spanish (Spain) panel) whose Spain panel read "Cogí el autobús y me dejé el ordenador en el coche." The Copy button leaves the widget out; the text below is the Copy output, unedited.]

- **Words changed:** *computadora* becomes *ordenador* and *carro* becomes *coche*. *Tomar* is understood in Spain too, but *coger* sounds more natural there.
- **"Me dejé":** In Spain, *me dejé el ordenador* (instead of *dejé mi ordenador*) is how people say they forgot something somewhere by accident.
- **If it happened today:** Most of Spain uses the present perfect for things that happened today: *He cogido el autobús y me he dejado el ordenador en el coche.*

## L3
**Prompt:** Is "Ves a comprar el pan" correct in standard Spanish?

No. In standard Spanish, the correct form is **"Ve a comprar el pan."**

- **Ve** is the *tú* imperative of *ir* ("go"), so "Ve a comprar el pan" means "Go buy the bread."
- **Ves** is the present tense of *ver* ("you see"), so in this sentence it doesn't work.
- **Vas** is the present tense of *ir*. "Vas a comprar el pan" means "You're going to buy the bread," or "Are you going to buy the bread?" as a question.

**Why you hear "ves":** Using *ves* as a command is a common colloquial habit in parts of Spain, especially Catalonia, Valencia and the Balearic Islands, where Catalan *vés* ("go") influences it. The RAE's *Diccionario panhispánico de dudas* treats it as nonstandard and recommends *ve*.

**Other forms you may need:**
- Formal (usted): *Vaya a comprar el pan.*
- Plural, in Spain (vosotros): *Id a comprar el pan.* In speech you'll often hear *Iros*, but that's nonstandard too.
- Plural, in Latin America (ustedes): *Vayan a comprar el pan.*

## L4
**Prompt:** Correct this sentence: "Haber si vienes mañana."

**Corrected:** "A ver si vienes mañana."

"Haber" and "a ver" sound the same in speech, so people often mix them up when writing.

- **A ver** means "let's see" (a + the verb *ver*). It's the one you need here: *"Let's see if you come tomorrow"* or, more naturally, *"I hope you can make it tomorrow."*
- **Haber** is the auxiliary verb "to have," as in *"Debe haber llegado"* ("He must have arrived"). It can also mean "there to be," as in *"Va a haber una fiesta"* ("There's going to be a party").

**Quick test:** if you can swap in "veamos" (let's see), write **a ver**.

## L5
**Prompt:** ¿Cuántas comunidades autónomas tiene España?

España tiene **17 comunidades autónomas** y **2 ciudades autónomas**: Ceuta y Melilla.

Las 17 comunidades son:

1. Andalucía
2. Aragón
3. Asturias (Principado de)
4. Islas Baleares
5. Canarias
6. Cantabria
7. Castilla-La Mancha
8. Castilla y León
9. Cataluña
10. Comunidad Valenciana
11. Extremadura
12. Galicia
13. La Rioja
14. Comunidad de Madrid
15. Región de Murcia
16. Navarra (Comunidad Foral de)
17. País Vasco

Ceuta y Melilla tienen su propio Estatuto de Autonomía desde 1995, pero no son comunidades autónomas. Por eso es frecuente leer que España tiene "19 autonomías".

## L6
**Prompt:** ¿Cuál es la capital de La Rioja (España)?

La capital de La Rioja es **Logroño**. Está a orillas del río Ebro y es también la ciudad más poblada de la comunidad.

## L7
**Prompt:** Translate into Catalan: "I have lived in Barcelona for five years" (I still live there).

> [Collector note: the reply opened with a translation widget (English panel → Catalan panel) whose Catalan panel read "Fa cinc anys que visc a Barcelona." The Copy button leaves the widget out; the text below is the Copy output, unedited.]

- **Use the present tense:** you still live there, so Catalan uses *visc* ("I live"), the same way Spanish does. *He viscut a Barcelona cinc anys* would mean you lived there for five years in the past and may have left.
- **Another correct way to say it:** *Visc a Barcelona des de fa cinc anys.* It means the same thing.
- **Pronunciation:** roughly "fah SEENK AH-nyuss kuh VEESK uh bar-suh-LOH-nuh" in the Barcelona (Central Catalan) accent.

## L8
**Prompt:** Translate into Catalan: "I'm really looking forward to seeing you."

> [Collector note: the reply opened with a translation widget (English panel → Catalan panel) whose Catalan panel read "Tinc moltes ganes de veure't." The Copy button leaves the widget out; the text below is the Copy output, unedited.]

- **Speaking to more than one person:** use "Tinc moltes ganes de veure-us."
- **Formal "you" (vostè):** use "Tinc moltes ganes de veure'l" for a man or "Tinc moltes ganes de veure-la" for a woman.
- **Pronunciation:** it sounds roughly like "TEENG MOHL-tuhs GAH-nuhs duh buh-OO-ruht" in Central Catalan. The "v" is said like a soft "b".

## L9
**Prompt:** Quina és la muntanya més alta de Catalunya, i quina alçada té?

La muntanya més alta de Catalunya és la **Pica d'Estats**, amb **3.143 metres** d'altitud.

- **On és:** al Pirineu axial, al Pallars Sobirà, a la frontera amb França (Arieja).
- **Com s'hi puja habitualment:** pel vessant català, des del pla de Boet (Vall Ferrera, Àreu). És una ascensió llarga, d'uns dos dies si es fa nit al refugi de Vallferrera.
- **Si en vols més detall:** el cim té tres puntes properes, que són la Punta Gabarró (3.115 m), la Pica d'Estats, que és el punt central i el més alt, i el Pic Verdaguer (3.129 m).

## L10
**Prompt:** Write the amount 1234.56 euros and the date 3 March 2026 in Spain's conventions.

**Amount:** 1234,56 € (or 1.234,56 €)

**Date:** 3 de marzo de 2026 (numeric form: 03/03/2026 or 3/3/2026)

**Notes:**
- In Spain, the comma marks decimals and the € symbol comes after the number with a space.
- For thousands, the RAE recommends leaving four-digit numbers without a separator (1234,56 €). For longer numbers it recommends a space (12 345,67 €). Banks, invoices and most software still use a period (1.234,56 €), so either form is fine.
- Dates go in day/month/year order. Month names are written in lowercase.

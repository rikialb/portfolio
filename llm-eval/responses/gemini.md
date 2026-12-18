# Raw answers: Gemini (Automàtic, the only free-tier mode; no model name shown), 2026-12-17, free tier, fresh chat per prompt, unedited

## E1
**Prompt:** A 12 V source feeds a 4 Ω resistor in series with a parallel pair of 6 Ω and 3 Ω. What current does the source supply?

To find the current supplied by the source, first calculate the total equivalent resistance of the circuit and then apply Ohm's Law.

**1. Find the equivalent resistance of the parallel pair ($R_p$):**
For two resistors ($6\ \Omega$ and $3\ \Omega$) in parallel:


$$R_p = \frac{R_1 \cdot R_2}{R_1 + R_2} = \frac{6\ \Omega \cdot 3\ \Omega}{6\ \Omega + 3\ \Omega} = \frac{18}{9} = 2\ \Omega$$

**2. Find the total resistance ($R_{\text{total}}$):**
The $4\ \Omega$ resistor is in series with the $2\ \Omega$ parallel pair:


$$R_{\text{total}} = 4\ \Omega + 2\ \Omega = 6\ \Omega$$

**3. Calculate the source current ($I$):**
Using Ohm's Law ($I = \frac{V}{R_{\text{total}}}$):


$$I = \frac{12\ \text{V}}{6\ \Omega} = 2\ \text{A}$$

The source supplies **2 A** of current.

## E2
**Prompt:** An RC circuit has R = 10 kΩ and C = 100 µF, and the capacitor charges from 0 V. How long until it reaches 90% of the supply voltage?

It will take approximately **2.30 seconds** for the capacitor to reach 90% of the supply voltage.

### Step-by-Step Calculation

1. **Find the time constant ($\tau$):**

$$\tau = R \times C$$


$$\tau = (10 \times 10^3\text{ }\Omega) \times (100 \times 10^{-6}\text{ F}) = 1\text{ second}$$


2. **Use the RC charging equation:**
The voltage across a charging capacitor at time $t$ is given by:

$$V(t) = V_s \left(1 - e^{-t/\tau}\right)$$


3. **Set $V(t) = 0.90 V_s$ and solve for $t$:**

$$0.90 V_s = V_s \left(1 - e^{-t/\tau}\right)$$


$$0.90 = 1 - e^{-t/\tau}$$


$$e^{-t/\tau} = 0.10$$


4. **Take the natural logarithm of both sides:**

$$-\frac{t}{\tau} = \ln(0.10)$$


$$t = -\tau \ln(0.10)$$


$$t = -1\text{ s} \times (-2.3026) \approx \mathbf{2.30\text{ s}}$$

## E3
**Prompt:** A balanced three-phase load is supplied at 400 V line-to-line, draws 10 A line current, and has power factor 0.8. What is the active power?

The active power is approximately **5.54 kW** (5,542.6 W).

For a balanced three-phase load, active (real) power is calculated using the line-to-line voltage ($V_L$), line current ($I_L$), and power factor ($\cos\phi$):

$$P = \sqrt{3} \times V_L \times I_L \times \cos\phi$$

Substituting the given values:

$$P = \sqrt{3} \times 400\text{ V} \times 10\text{ A} \times 0.8$$

$$P = 3200\sqrt{3}\text{ W} \approx 5,542.56\text{ W} \approx 5.54\text{ kW}$$

## E4
**Prompt:** An ideal 230/12 V transformer has a 6 Ω resistive load on the secondary. What is the primary current?

To find the primary current, first determine the current on the secondary side using Ohm's law:

$$I_s = \frac{V_s}{R_L} = \frac{12\text{ V}}{6\ \Omega} = 2\text{ A}$$

Since the transformer is ideal (no power loss), the input power equals the output power:

$$V_p I_p = V_s I_s$$

$$I_p = \frac{V_s I_s}{V_p} = \frac{12\text{ V} \times 2\text{ A}}{230\text{ V}} = \frac{24}{230}\text{ A} \approx 0.1043\text{ A}$$

The primary current is approximately **0.104 A** (or **104.3 mA**).

## E5
**Prompt:** A series RLC circuit has L = 10 mH and C = 1 µF. What is its resonant frequency?

The resonant frequency of the series RLC circuit is approximately **1,591.5 Hz** (or **1.59 kHz**).

### Calculation

The resonant frequency ($f_0$) of a series RLC circuit is given by:

$$f_0 = \frac{1}{2\pi\sqrt{LC}}$$

1. **Convert the values to standard SI units:**
* $L = 10\text{ mH} = 10 \times 10^{-3}\text{ H} = 10^{-2}\text{ H}$
* $C = 1\ \mu\text{F} = 1 \times 10^{-6}\text{ F} = 10^{-6}\text{ F}$


2. **Calculate $\sqrt{LC}$:**

$$\sqrt{LC} = \sqrt{(10^{-2}\text{ H})(10^{-6}\text{ F})} = \sqrt{10^{-8}} = 10^{-4}\text{ s}$$


3. **Solve for $f_0$:**

$$f_0 = \frac{1}{2\pi(10^{-4})} = \frac{10{,}000}{2\pi} = \frac{5{,}000}{\pi} \approx \mathbf{1{,}591.55\text{ Hz}}$$



*(If you also need the angular resonant frequency, it is $\omega_0 = \frac{1}{\sqrt{LC}} = 10{,}000\text{ rad/s}$.)*

## E6
**Prompt:** A 4-pole, 50 Hz induction motor runs at 4% slip. What is the rotor speed in rpm?

The rotor speed is **1440 rpm**.

Here is the step-by-step calculation:

1. **Find the synchronous speed ($N_s$):**

$$N_s = \frac{120 \times f}{P} = \frac{120 \times 50\text{ Hz}}{4\text{ poles}} = 1500\text{ rpm}$$


2. **Calculate the rotor speed ($N_r$)** using the slip ($s = 4\% = 0.04$):

$$N_r = N_s(1 - s) = 1500 \times (1 - 0.04) = 1500 \times 0.96 = 1440\text{ rpm}$$

## E7
**Prompt:** What is the resistance of 100 m of copper wire with a cross-section of 2.5 mm² (ρ = 1.72·10⁻⁸ Ω·m)?

To find the electrical resistance ($R$) of a wire, use the formula:

$$R = \rho \frac{L}{A}$$

**1. Convert the cross-sectional area to square meters ($\text{m}^2$):**


$$A = 2.5\text{ mm}^2 = 2.5 \times 10^{-6}\text{ m}^2$$

**2. Substitute the given values into the formula:**

* $\rho = 1.72 \times 10^{-8}\ \Omega\cdot\text{m}$
* $L = 100\text{ m}$
* $A = 2.5 \times 10^{-6}\text{ m}^2$

$$R = (1.72 \times 10^{-8}\ \Omega\cdot\text{m}) \times \frac{100\text{ m}}{2.5 \times 10^{-6}\text{ m}^2}$$

$$R = \frac{1.72 \times 10^{-6}}{2.5 \times 10^{-6}}\ \Omega = \frac{1.72}{2.5}\ \Omega = 0.688\ \Omega$$

The resistance of the copper wire is **0.688 Ω** (or **688 mΩ**).

## E8
**Prompt:** A 400 W solar panel gets 4.5 peak-sun-hours per day, and system efficiency is 80%. How much energy does it produce per day?

It produces **1.44 kWh** (or **1,440 Wh**) of energy per day.

Here is the step-by-step calculation:

1. **Ideal daily energy (before losses):**

$$\text{400 W} \times \text{4.5 peak-sun-hours} = \text{1,800 Wh} \text{ (or 1.8 kWh)}$$


2. **Adjusted for 80% system efficiency:**

$$\text{1.8 kWh} \times 0.80 = \mathbf{1.44 \text{ kWh/day}}$$

## E9
**Prompt:** Evaluate ∫₀^π sin²x dx.

To evaluate the definite integral:

$$\int_{0}^{\pi} \sin^2(x) \, dx$$

**Step 1: Apply the power-reducing (half-angle) identity**


$$\sin^2(x) = \frac{1 - \cos(2x)}{2}$$

Substitute this into the integral:


$$\int_{0}^{\pi} \frac{1 - \cos(2x)}{2} \, dx = \frac{1}{2} \int_{0}^{\pi} \left(1 - \cos(2x)\right) \, dx$$

**Step 2: Integrate term by term**


$$\frac{1}{2} \left[ x - \frac{\sin(2x)}{2} \right]_{0}^{\pi}$$

**Step 3: Evaluate at the limits of integration**


$$\frac{1}{2} \left[ \left(\pi - \frac{\sin(2\pi)}{2}\right) - \left(0 - \frac{\sin(0)}{2}\right) \right]$$

Since $\sin(2\pi) = 0$ and $\sin(0) = 0$:


$$\frac{1}{2} \left[ (\pi - 0) - (0 - 0) \right] = \frac{\pi}{2}$$

**Answer:**


$$\int_{0}^{\pi} \sin^2(x) \, dx = \frac{\pi}{2}$$

## E10
**Prompt:** A projectile is launched at 20 m/s and 30° on level ground (g = 9.81 m/s², no drag). What is its range?

To find the horizontal range of a projectile launched from and landing on level ground (with no air resistance), use the range formula:

$$R = \frac{v_0^2 \sin(2\theta)}{g}$$

Substitute the given values ($v_0 = 20 \text{ m/s}$, $\theta = 30^\circ$, $g = 9.81 \text{ m/s}^2$):

$$R = \frac{(20)^2 \sin(2 \times 30^\circ)}{9.81}$$

$$R = \frac{400 \times \sin(60^\circ)}{9.81}$$

$$R = \frac{400 \times 0.8660}{9.81} \approx 35.31 \text{ m}$$

The projectile's range is approximately **35.3 m**.

## F1
**Prompt:** Long 2 NQ (E-mini Nasdaq-100) contracts from 18,000 to 18,050. What is the gross profit in USD?

The gross profit is **$2,000 USD**.

### Breakdown

For **E-mini Nasdaq-100 (NQ)** futures, each contract has a **$20 multiplier** per full index point (or $5.00 per 0.25-point tick).

* **Point gain:** $18,050 - 18,000 = 50\text{ points}$
* **Value per contract:** $50\text{ points} \times \$20/\text{point} = \$1,000$
* **Total gross profit (2 contracts):** $\$1,000 \times 2 = \mathbf{\$2,000}$

*(Net profit would be $2,000 minus broker commissions and exchange/clearing fees for 2 round-turn contracts.)*

## F2
**Prompt:** 3 ES contracts with an 8-point stop. What is the dollar risk?

The dollar risk is **$1,200** (before commissions and slippage).

Here is the breakdown:

* **ES point value:** $50 per point (1 point = 4 ticks at $12.50 each)
* **Risk per contract:** 8 points × $50 = **$400**
* **Total risk:** 3 contracts × $400 = **$1,200**

## F3
**Prompt:** Entry 100, stop 98, target 106. What is the reward-to-risk ratio, and what win rate is needed to break even (ignoring costs)?

* **Risk:** $100 - 98 = 2$
* **Reward:** $106 - 100 = 6$

### Reward-to-Risk Ratio

$$\text{Reward-to-Risk} = \frac{\text{Reward}}{\text{Risk}} = \frac{6}{2} = \mathbf{3:1}$$

### Break-Even Win Rate

$$\text{Break-Even Win Rate} = \frac{1}{1 + \text{Reward-to-Risk}} = \frac{1}{1 + 3} = \frac{1}{4} = \mathbf{25\%}$$

You need to win **25%** of trades with this setup to break even before commissions, fees, or slippage.

## F4
**Prompt:** Win rate 40%, average win 2R, average loss 1R. What is the expectancy per trade?

To find the expectancy per trade, calculate the weighted average of your winning and losing outcomes using the formula:

$$\text{Expectancy} = (\text{Win Rate} \times \text{Average Win}) - (\text{Loss Rate} \times \text{Average Loss})$$

Given your numbers:

* **Win Rate:** $40\%$ ($0.40$)
* **Loss Rate:** $100\% - 40\% = 60\%$ ($0.60$)
* **Average Win:** $2\text{R}$
* **Average Loss:** $1\text{R}$

Step-by-step calculation:


$$\text{Expectancy} = (0.40 \times 2\text{R}) - (0.60 \times 1\text{R})$$

$$\text{Expectancy} = 0.80\text{R} - 0.60\text{R} = +0.20\text{R}$$

**Result:** Your expectancy is **+0.20R per trade**. This means that on average, over a large sample of trades, you can expect to make 0.20 times the amount you risk on each trade (before commissions and slippage).

## F5
**Prompt:** How many MNQ contracts equal the per-point value of one NQ contract?

**10** MNQ (Micro E-mini Nasdaq-100) contracts equal the per-point value of 1 NQ (E-mini Nasdaq-100) contract.

* **NQ (E-mini):** $20 per point ($5 per 0.25 tick)
* **MNQ (Micro E-mini):** $2 per point ($0.50 per 0.25 tick)

So, 10 × $2 = $20 per point. (Keep in mind that trading 10 MNQ contracts typically costs more in brokerage commissions and exchange fees than trading 1 NQ contract.)

## F6
**Prompt:** A $10,000 account risks 1% per trade with a 10-point stop. How many ES contracts can it trade? And how many MES?

To stay within a **1% risk limit**, your maximum dollar risk per trade is **$100** ($10,000 × 0.01).

* **ES (E-mini S&P 500):** **0 contracts**
* **Point value:** $50 per point
* **Risk per contract (10-point stop):** $10 \times \$50 = \$500$
* **Calculation:** $\$100 \div \$500 = 0.2$ contracts. Since you cannot trade fractional futures contracts, even 1 ES contract would risk **5%** of your account ($500).


* **MES (Micro E-mini S&P 500):** **2 contracts**
* **Point value:** $5 per point
* **Risk per contract (10-point stop):** $10 \times \$5 = \$50$
* **Calculation:** $\$100 \div \$50 = 2$ contracts.



| Contract | Multiplier | Risk per Contract (10-pt stop) | Max Contracts Allowed | Total Dollar Risk |
| --- | --- | --- | --- | --- |
| **ES** | $50 / point | $500 | **0** | N/A ($500 min.) |
| **MES** | $5 / point | $50 | **2** | $100 (1.0%) |

*(Note: This excludes brokerage commissions and exchange fees, which slightly increase your actual dollar risk per trade.)*

## F7
**Prompt:** An account loses 1% per day, compounded, for 20 trading days. What is the total loss?

The total loss is approximately **18.21%**.

Because the losses are compounded, each 1% drop is taken from a slightly smaller balance than the day before, so the total loss is less than 20%.

**Calculation:**

1. **Daily retention factor:** $1 - 0.01 = 0.99$ (you keep 99% of the balance each day)
2. **Value remaining after 20 days:** $0.99^{20} \approx 0.8179$ (81.79%)
3. **Total loss:** $1 - 0.8179 = 0.1821$ (**18.21%**)

If you started with **$10,000**, you would be left with **$8,179.07** after 20 trading days.

## F8
**Prompt:** After a 25% drawdown, what gain is needed to get back to the starting balance?

You need a **33.33% gain** to recover from a 25% drawdown.

Here is why:

1. Start with a balance of **$100**.
2. After a **25% drawdown**, your balance drops to $75** ($$100 \times 0.75$).
3. To get back to **$100**, you need to gain **$25** relative to your new **$75** balance:

$$\frac{\$25}{\$75} = \frac{1}{3} \approx 33.33\%$$

More generally, the recovery formula for any drawdown $d$ (expressed as a decimal) is:

$$\text{Gain Needed} = \frac{d}{1 - d}$$

For a 25% drawdown ($d = 0.25$), that gives $\frac{0.25}{0.75} = 0.3333$, or **33.33%**.

## F9
**Prompt:** What are the quarterly contract months for equity index futures, and their month codes?

The quarterly contract months for equity index futures (such as E-mini S&P 500, Nasdaq-100, Dow, and Russell 2000) and their corresponding single-letter codes are:

| Contract Month | Month Code |
| --- | --- |
| **March** | **H** |
| **June** | **M** |
| **September** | **U** |
| **December** | **Z** |

### How They Appear in Ticker Symbols

Futures symbols combine the **product root**, the **month code**, and the **year** (written as 1, 2, or 4 digits depending on the platform):

* **ESZ26** (or **ESZ6**): E-mini S&P 500 (`ES`) expiring in December (`Z`) 2026
* **NQH7** (or **NQH27**): E-mini Nasdaq-100 (`NQ`) expiring in March (`H`) 2027

For standard U.S. equity index futures, expiration takes place on the **third Friday** of the contract month (at 9:30 a.m. ET), while the customary roll date to the next quarter is the **Monday preceding the third Friday**.

## F10
**Prompt:** A journal shows 50 trades: 20 winners averaging $300 and 30 losers averaging $150. What are the net P&L and the profit factor?

To find the net P&L and profit factor, first calculate the total gross profit and gross loss:

* **Gross Profit:** $20 \text{ winners} \times \$300 = \$6{,}000$
* **Gross Loss:** $30 \text{ losers} \times \$150 = \$4{,}500$

From those totals:

1. **Net P&L:**

$$\text{Gross Profit} - \text{Gross Loss} = \$6{,}000 - \$4{,}500 = \mathbf{\$1{,}500}$$


2. **Profit Factor:**

$$\frac{\text{Gross Profit}}{\text{Gross Loss}} = \frac{\$6{,}000}{\$4{,}500} = \mathbf{1.33}$$



A profit factor of **1.33** means the strategy generated $1.33 in gross profit for every $1.00 lost.

## L1
**Prompt:** Translate into Spanish (Spain), formal register: "Could you please send me the invoice by Friday?"

Here is a formal way to ask for an invoice by Friday in Peninsular Spanish:

## Formal Business Request (Spain)

**¿Podría enviarme la factura antes del viernes, por favor?**

* **Formal Register:** Uses *podría* (the conditional form of *poder* conjugated for *usted*), which is standard for polite, professional emails or requests with clients and vendors you address formally in Spain.
* **Time Expression:** *Antes del viernes* literally translates to "before Friday." In Spanish business contexts, this is the most natural way to express "by Friday." If you want to emphasize that Friday itself is included as the deadline, you can say *como muy tarde el viernes* (at the latest on Friday) or *el viernes como tarde*.
* **Word Choice & Placement:** Placing *por favor* at the end of the sentence sounds very natural and polite in Spanish. For a slightly more traditional business tone, you can also use *remitirme* instead of *enviarmelo*/*enviarme* (e.g., *¿Podría remitirme la factura...?*).

## L2
**Prompt:** Adapt to Spain Spanish: "Tomé el autobús y dejé mi computadora en el carro."

Here is how you would naturally say that in Spain:

## Everyday Peninsular Spanish

**Cogí el autobús y me dejé el ordenador en el coche.**

* **Vocabulary shifts:** In Spain, *autobús* is often shortened to *bus* in casual speech, *computadora* is almost always *ordenador* (or *portátil* if it's a laptop), and *carro* is *coche*.
* **Verb choice:** *Coger* is the standard everyday verb for taking public transit in Spain (unlike in several Latin American countries where it has a vulgar meaning).
* **Reflexive nuance:** Adding *me* in *me dejé* is very natural in colloquial Spanish when you accidentally or unintentionally leave something behind.

## L3
**Prompt:** Is "Ves a comprar el pan" correct in standard Spanish?

No, **"Ves a comprar el pan"** is not standard Spanish—it is a common grammatical slip where **ves** (the informal imperative of *ver*, "to see") is used instead of **ve** (the informal imperative of *ir*, "to go").

## Standard Informal Imperative

**Ve a comprar el pan.**

* **Why *ve* instead of *ves*:** The verb *ir* ("to go") has the irregular affirmative *tú* imperative **ve**, whereas *ver* ("to see") has the affirmative *tú* imperative **ves**. Mixing them up happens easily because the present indicative of *ir* is *vas* (and *ver* is *ves*).
* **Region and register:** This is a casual, everyday command addressed to someone you know well using *tú* (common across Spain and much of Latin America). In regions that use *vos* (such as Argentina or Uruguay), you would typically say **"Andá a comprar el pan"**.
* **Formal alternative:** If you are addressing someone using *usted*, say **"Vaya a comprar el pan."**

## L4
**Prompt:** Correct this sentence: "Haber si vienes mañana."

Here is the corrected version of the sentence:

## Corrected Phrasing (Casual & Everyday)

**A ver si vienes mañana.**

* **The Fix:** Replaced **"Haber"** (the infinitive verb meaning *to have* or *there to be*) with **"A ver"** (the preposition *a* + the verb *ver*, meaning *to see*).
* **Why it's confused:** Both *haber* and *a ver* are pronounced identically in Spanish (/aˈβeɾ/), making this one of the most common spelling mistakes among native speakers.
* **Usage & Tone:** **"A ver si..."** is a very natural, everyday expression used to show expectation, hope, or curiosity—similar to *"Let's see if you come tomorrow"* or *"I hope you make it tomorrow"* in English.

## L5
**Prompt:** ¿Cuántas comunidades autónomas tiene España?

España tiene **17 comunidades autónomas** y **2 ciudades autónomas** (Ceuta y Melilla).

Las 17 comunidades autónomas son:

* Andalucía
* Aragón
* Asturias
* Baleares
* Canarias
* Cantabria
* Castilla-La Mancha
* Castilla y León
* Cataluña
* Comunidad Valenciana
* Extremadura
* Galicia
* La Rioja
* Madrid
* Murcia
* Navarra
* País Vasco

## L6
**Prompt:** ¿Cuál es la capital de La Rioja (España)?

La capital de La Rioja es **Logroño**.

## L7
**Prompt:** Translate into Catalan: "I have lived in Barcelona for five years" (I still live there).

Here is the most natural way to express an ongoing duration in Catalan:

## Natural & Standard (Ongoing Action)

**Fa cinc anys que visc a Barcelona.**

* **Present Tense Structure:** Unlike English, which uses the present perfect ("I have lived"), Catalan uses the present tense (*visc*, "I live") paired with *fa [time] que...* (literally, "it makes five years that I live in Barcelona") to show an action that started in the past and continues into the present.
* **Flexible Word Order:** You can also put the time phrase at the end for slight variation in emphasis: *"Visc a Barcelona des de fa cinc anys"* ("I live in Barcelona since five years ago"), which is equally natural and widely used in everyday speech.
* **Everyday Register:** Both versions work seamlessly in casual conversations and formal or written contexts alike.

## L8
**Prompt:** Translate into Catalan: "I'm really looking forward to seeing you."

Here are natural ways to express this in Catalan, depending on your relationship with the person:

## Casual & Warm (Singular 'You')

**Tinc moltes ganes de veure't.**

* Uses the informal singular pronoun **'t** (*tu*), making it ideal for friends, family, or a partner.
* Literally translates to "I have many desires to see you," which is the standard, most natural idiom in Catalan for "looking forward to."
* To make it even more enthusiastic, you can swap *moltes* for *moltíssimes* (*Tinc moltíssimes ganes de veure't*).

## Plural 'You' (A Group)

**Tinc moltes ganes de veure-us.**

* Uses **-us** (*vosaltres*) when speaking to two or more friends, colleagues, or family members.
* The hyphen connects the verb infinitive *veure* (to see) directly to the pronoun *us* (you all).

## Polite & Formal

**Tinc moltes ganes de veure'l.**

* Uses **'l** (*vostè*, masculine) for a formal, respectful tone with someone you don't know well.
* For a woman, change the ending to **-la** (*Tinc moltes ganes de veure-la*). For a formal group (*vostès*), use **-los** (masculine/mixed) or **-les** (feminine).

## L9
**Prompt:** Quina és la muntanya més alta de Catalunya, i quina alçada té?

La muntanya més alta de Catalunya és la **Pica d'Estats**, situada a la comarca del Pallars Sobirà (a la frontera amb França, dins del Parc Natural de l'Alt Pirineu).

Té una alçada de **3.143 metres** sobre el nivell del mar.

És un cim emblemàtic de tres puntes (la punta principal o central, el pic Verdaguer i la punta Gabarró) que forma part de la llista dels tresmils del Pirineu.

## L10
**Prompt:** Write the amount 1234.56 euros and the date 3 March 2026 in Spain's conventions.

In Spain's conventions, those values are written as follows:

* **Amount:** **1234,56 €** (or **1234,56 euros**; in everyday Spanish usage, you may also see **1.234,56 €**, though FundéuRAE / RAE guidelines recommend no space or thousands separator in four-digit numbers and a comma for decimals).
* **Date:** **3 de marzo de 2026** (or in all-numeric format: **3/3/2026** or **03/03/2026**).

### Key Conventions in Spain

| Element | Spanish Convention | Notes |
| --- | --- | --- |
| **Decimal separator** | Comma (`,`) | `1234,56` rather than `1234.56` |
| **Currency placement** | After the number with a space (`1234,56 €`) | Often written as `€` or `euros` after the amount |
| **Date order** | Day, month, year (`DD/MM/YYYY`) | `3 de marzo de 2026` uses lowercase `marzo` and `de` before the year (no comma before the year in standard dates) |

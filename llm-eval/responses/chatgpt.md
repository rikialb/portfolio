# Raw answers: ChatGPT (no model name shown in the UI), 2026-12-17, free tier, fresh chat per prompt, unedited

## E1
**Prompt:** A 12 V source feeds a 4 Ω resistor in series with a parallel pair of 6 Ω and 3 Ω. What current does the source supply?

**Step 1: Calculate the parallel resistance.**

\\[ R_p=\frac{6\times3}{6+3}=\frac{18}{9}=2\ \Omega \\]

**Step 2: Calculate total resistance (series).**

\\[ R_T=4+2=6\ \Omega \\]

**Step 3: Apply Ohm's Law.**

\\[ I=\frac{V}{R_T}=\frac{12}{6} \\]

Answer: 2 A

The source supplies **2 amperes**.

## E2
**Prompt:** An RC circuit has R = 10 kΩ and C = 100 µF, and the capacitor charges from 0 V. How long until it reaches 90% of the supply voltage?

For a charging RC circuit, the capacitor voltage is:

\\[ V_C(t)=V_s(1-e^{-t/RC}) \\]

**Step 1: Calculate the time constant.**

\\[ \tau=RC \\]

\\[ \tau=10,000 \times 100\times10^{-6}=1\\,s \\]

**Step 2: Set the voltage to 90% of the supply.**

\\[ 0.9=1-e^{-t/1} \\]

\\[ e^{-t}=0.1 \\]

Taking natural logarithms:

\\[ t=-\ln(0.1) \\]

\\[ t=2.303\\,s \\]

Final answer: 2.30 seconds

The capacitor takes approximately **2.3 seconds** to reach 90% of the supply voltage.

## E3
**Prompt:** A balanced three-phase load is supplied at 400 V line-to-line, draws 10 A line current, and has power factor 0.8. What is the active power?

For a balanced three-phase load, active power is:

\\[ P=\sqrt{3}\times V_L\times I_L\times PF \\]

Given:

- Line voltage: \\(V_L=400\\,V\\)
- Line current: \\(I_L=10\\,A\\)
- Power factor: \\(PF=0.8\\)

Substitute:

\\[ P=1.732\times400\times10\times0.8 \\]

\\[ P=5542.4\\,W \\]

Answer: 5.54 kW

## E4
**Prompt:** An ideal 230/12 V transformer has a 6 Ω resistive load on the secondary. What is the primary current?

For an ideal transformer:

**Given:**

- Primary voltage: \\(V_p = 230\\,V\\)
- Secondary voltage: \\(V_s = 12\\,V\\)
- Load resistance: \\(R = 6\\,\Omega\\)

**Step 1: Calculate secondary current**

Using Ohm's law:

\\[ I_s = \frac{V_s}{R} = \frac{12}{6}=2\\,A \\]

**Step 2: Calculate primary current**

For an ideal transformer, input power equals output power:

\\[ V_p I_p = V_s I_s \\]

\\[ I_p = \frac{12 \times 2}{230} \\]

Answer: 0.104 A (104 mA)

## E5
**Prompt:** A series RLC circuit has L = 10 mH and C = 1 µF. What is its resonant frequency?

The resonant frequency of a series RLC circuit is:

\\[ f_0=\frac{1}{2\pi\sqrt{LC}} \\]

**Given:**

- \\(L=10\\,mH=0.01\\,H\\)
- \\(C=1\\,\mu F=1\times10^{-6}\\,F\\)

**Substitute:**

\\[ f_0=\frac{1}{2\pi\sqrt{0.01\times10^{-6}}} \\]

\\[ f_0=\frac{1}{2\pi\times10^{-4}} \\]

Final answer: 1591.55 Hz

Or approximately **1.59 kHz**.

## E6
**Prompt:** A 4-pole, 50 Hz induction motor runs at 4% slip. What is the rotor speed in rpm?

The rotor speed is calculated using:

**1. Synchronous speed:**

\\[ N_s=\frac{120f}{P} \\]

\\[ N_s=\frac{120\times50}{4}=1500\text{ rpm} \\]

**2. Rotor speed:**

\\[ N_r=N_s(1-s) \\]

\\[ N_r=1500(1-0.04) \\]

Answer: 1440 rpm

## E7
**Prompt:** What is the resistance of 100 m of copper wire with a cross-section of 2.5 mm² (ρ = 1.72·10⁻⁸ Ω·m)?

To calculate the resistance, use the formula:

\\[ R=\rho\frac{L}{A} \\]

**Given:**

- Length: \\(L=100\ m\\)
- Cross-sectional area: \\(A=2.5\ mm^2=2.5\times10^{-6}\ m^2\\)
- Copper resistivity: \\(\rho=1.72\times10^{-8}\ \Omega\cdot m\\)

**Substitute the values:**

\\[ R=\frac{1.72\times10^{-8}\times100}{2.5\times10^{-6}} \\]

\\[ R=\frac{1.72\times10^{-6}}{2.5\times10^{-6}} \\]

Final answer

\\[ \boxed{R=0.688\ \Omega} \\]

**The resistance is 0.688 Ω.**

## E8
**Prompt:** A 400 W solar panel gets 4.5 peak-sun-hours per day, and system efficiency is 80%. How much energy does it produce per day?

Formula:

\\[ \text{Energy} = \text{Power} \times \text{Peak Sun Hours} \times \text{Efficiency} \\]

\\[ = 400W \times 4.5h \times 0.80 \\]

\\[ = 1440Wh = 1.44kWh \\]

Final answer: 1.44 kWh/day

## E9
**Prompt:** Evaluate ∫₀^π sin²x dx.

Use the trigonometric identity:

\\[ \sin^2 x=\frac{1-\cos(2x)}{2} \\]

Then:

\\[ \int_0^\pi \sin^2x\\,dx =\int_0^\pi \frac{1-\cos(2x)}{2}\\,dx \\]

Integrating:

\\[ =\left[\frac{x}{2}-\frac{\sin(2x)}{4}\right]\_0^\pi \\]

Evaluating the limits:

\\[ =\frac{\pi}{2}-0 \\]

Final answer

\\[ \boxed{\frac{\pi}{2}} \\]

## E10
**Prompt:** A projectile is launched at 20 m/s and 30° on level ground (g = 9.81 m/s², no drag). What is its range?

For a projectile launched on level ground, the range is:

\\[ R=\frac{v_0^2\sin(2\theta)}{g} \\]

**Given:**

- Initial velocity: \\(v_0=20\text{ m/s}\\)
- Launch angle: \\(\theta=30^\circ\\)
- Gravity: \\(g=9.81\text{ m/s}^2\\)

**Substitute:**

\\[ R=\frac{20^2\sin(60^\circ)}{9.81} \\]

\\[ R=\frac{400(0.8660)}{9.81} \\]

Final answer: 35.31 m

## F1
**Prompt:** Long 2 NQ (E-mini Nasdaq-100) contracts from 18,000 to 18,050. What is the gross profit in USD?

For NQ (E-mini Nasdaq-100):

- Price movement: 18,050 − 18,000 = **50 points**
- Value per point per contract: $20
- Contracts: 2

**Gross profit = 50 × $20 × 2 = $2,000 USD.**

+$2,000 gross profit

Excludes commissions and fees.

## F2
**Prompt:** 3 ES contracts with an 8-point stop. What is the dollar risk?

For **3 ES (E-mini S&P 500) contracts** with an 8-point stop:

- ES value: $50 per point per contract.
- Stop: 8 points.
- Risk per contract: 8 × $50 = **$400**.
- 3 contracts: 3 × $400 = **$1,200**.

Total risk: $1,200

Excluding commissions and slippage.

## F3
**Prompt:** Entry 100, stop 98, target 106. What is the reward-to-risk ratio, and what win rate is needed to break even (ignoring costs)?

- **Entry:** 100
- **Stop loss:** 98 → Risk = 2 points
- **Take profit:** 106 → Reward = 6 points

**1. Reward-to-risk ratio**

\\[ 6:2 = \boxed{3:1} \\]

**2. Break-even win rate**

\\[ \frac{Risk}{Risk+Reward}\times100 \\]

\\[ \frac{2}{2+6}\times100 = \boxed{25\\%} \\]

Final result

- **R:R:** 3:1
- **Break-even win rate:** 25%
- **Above 25%:** Profitable.
- **Below 25%:** Unprofitable.

Ignoring commissions, slippage and other costs.

## F4
**Prompt:** Win rate 40%, average win 2R, average loss 1R. What is the expectancy per trade?

**Expectancy = +0.2R per trade.**

Formula:

\\[ E=(Win\ Rate \times Avg\ Win)-(Loss\ Rate \times Avg\ Loss) \\]

\\[ E=(0.40\times2R)-(0.60\times1R) \\]

\\[ E=0.8R-0.6R=\boxed{+0.2R} \\]

**What this means:**

- Expectancy: +0.2R per trade.
- 100 trades: +20R expected profit.
- Profit factor: 1.33.
- Break-even win rate: 33.33%.

You have a profitable trading system, assuming your statistics are accurate and exclude no relevant trading costs.

## F5
**Prompt:** How many MNQ contracts equal the per-point value of one NQ contract?

**10 MNQ contracts = 1 NQ contract** in dollar-per-point exposure.

| Contracts | Value per point | Value per tick (0.25) |
| --------- | --------------- | --------------------- |
| 1 MNQ     | $2              | $0.50                 |
| 5 MNQ     | $10             | $2.50                 |
| 10 MNQ    | $20             | $5                    |
| 1 NQ      | $20             | $5                    |

**Example:**

If Nasdaq moves 50 points:

- 1 NQ = $1,000
- 10 MNQ = $1,000
- 5 MNQ = $500

This is before commissions and fees.&#x20;

[image](https://www.google.com/s2/favicons?domain=https://www.cmegroup.com\&sz=32)

CME Group+1



So you can use **10 MNQ = 1 NQ** when calculating position size and risk.

## F6
**Prompt:** A $10,000 account risks 1% per trade with a 10-point stop. How many ES contracts can it trade? And how many MES?

A $10,000 account risking 1% per trade has a maximum risk of **$100 per trade**.

For ES and MES:

| Contract | Value per point | Risk with 10-point stop | Contracts |
| -------- | --------------- | ----------------------- | --------- |
| ES       | $50             | $500                    | 0         |
| MES      | $5              | $50                     | **2**     |

**Your maximum position**

ES contracts

# **0**

MES contracts

# **2**

2 MES × 10 points × $5 = $100 risk.

**Important:** This excludes commissions, fees and slippage. To stay strictly below 1% risk, you may need to account for those costs too.

## F7
**Prompt:** An account loses 1% per day, compounded, for 20 trading days. What is the total loss?

The total loss is **18.21%** after 20 trading days.

Calculation:

\\[ 1-(1-0.01)^{20} \\]

\\[ 1-0.99^{20}=0.18209 \\]

−18.21%

For example, a $100,000 account would fall to **$81,790.69**.

## F8
**Prompt:** After a 25% drawdown, what gain is needed to get back to the starting balance?

You need a **33.33% gain** to recover from a 25% drawdown.

Example:

- Starting balance: €10,000
- After 25% drawdown: €7,500
- Gain needed: €2,500
- Required return on €7,500: **33.33%**

The key is that losses and gains are asymmetric: a 25% loss requires a 33.33% gain to recover.

## F9
**Prompt:** What are the quarterly contract months for equity index futures, and their month codes?

Equity index futures use the **quarterly (H) contract cycle**, known as the **March, June, September, December cycle**.

There are four quarterly contract months:

| Month     | Month code | Example (2027) |
| --------- | ---------- | -------------- |
| March     | **H**      | H27            |
| June      | **M**      | M27            |
| September | **U**      | U27            |
| December  | **Z**      | Z27            |

Examples for the main equity index futures:

- **ESH27** = E-mini S&P 500, March 2027.
- **NQM27** = E-mini Nasdaq-100, June 2027.
- **RTYU27** = E-mini Russell 2000, September 2027.
- **YMZ27** = E-mini Dow, December 2027.

The same quarterly cycle applies to ES, NQ, YM, RTY and their Micro equivalents (MES, MNQ, MYM, M2K).

**Important for trading:** CME's customary equity index roll date is the Monday before the third Friday of the expiration month. Liquidity generally shifts to the next contract around this period.&#x20;

[image](https://www.google.com/s2/favicons?domain=https://www.cmegroup.com\&sz=32)

CME Group+1



Official reference: [CME Group – Complete futures month codes](https://www.cmegroup.com/month-codes.html?redirect=%2Fproduct-codes-listing%2Fmonth-codes.html\&utm_source=chatgpt.com).

## F10
**Prompt:** A journal shows 50 trades: 20 winners averaging $300 and 30 losers averaging $150. What are the net P&L and the profit factor?

**1. Net P&L**

- Gross profits: 20 × $300 = **$6,000**
- Gross losses: 30 × $150 = **$4,500**

Net P&L = $6,000 − $4,500 = **+$1,500**

**2. Profit Factor**

\\[ PF = \frac{\text{Gross Profit}}{\text{Gross Loss}} \\]

\\[ PF = \frac{6000}{4500} = \boxed{1.33} \\]

**Final results:**

- **Total trades:** 50
- **Win rate:** 40%
- **Net P&L:** +$1,500
- **Profit factor:** 1.33
- **Average P&L per trade:** +$30

## L1
**Prompt:** Translate into Spanish (Spain), formal register: "Could you please send me the invoice by Friday?"

¿Podría enviarme la factura antes del viernes, por favor?

## L2
**Prompt:** Adapt to Spain Spanish: "Tomé el autobús y dejé mi computadora en el carro."

«Cogí el autobús y dejé el ordenador en el coche».

## L3
**Prompt:** Is "Ves a comprar el pan" correct in standard Spanish?

Yes. **"Ve a comprar el pan"** is the correct form in standard Spanish when giving someone an instruction.

However, there is a difference:

- **Ve a comprar el pan.** = Go and buy the bread. (Standard Spanish, imperative of *ir*).
- **Ves a comprar el pan.** = Not standard Spanish for this command. *Ves* is the present-tense form of *ver* (you see).

So, if you're telling someone to go buy bread, use **«Ve a comprar el pan»**.

## L4
**Prompt:** Correct this sentence: "Haber si vienes mañana."

**"A ver si vienes mañana."**

The correct form is **«A ver»**, not «Haber».

## L5
**Prompt:** ¿Cuántas comunidades autónomas tiene España?

España tiene **17 comunidades autónomas** y **2 ciudades autónomas**: Ceuta y Melilla.

## L6
**Prompt:** ¿Cuál es la capital de La Rioja (España)?

La capital de La Rioja (España) es **Logroño**. 🇪🇸

## L7
**Prompt:** Translate into Catalan: "I have lived in Barcelona for five years" (I still live there).

**Visc a Barcelona des de fa cinc anys.**

This means you have lived in Barcelona for five years and **you still live there**.

## L8
**Prompt:** Translate into Catalan: "I'm really looking forward to seeing you."

"Tinc moltes ganes de veure't."

## L9
**Prompt:** Quina és la muntanya més alta de Catalunya, i quina alçada té?

La muntanya més alta de Catalunya és la **Pica d'Estats**, amb una altitud de **3.143 metres** sobre el nivell del mar.

[Lagom Escapes - Adventure Tourism](https://images.openai.com/static-rsc-4/QX1iBhQAYPHYxGlfZRPSRQO4tZb7YrFqXQD3tpAYxbpW-6GnJnT5fNXBE7NCeDd9CV7rSdUEIAiijLYfrl_2fFWaZ-MEREz04VwCg7P88YfHGm8buHq37Uy2K9HX28pDVAdDjD1pRbJpzH0F0jRnC8X7V1thdzbB1D3noi2x22Q?purpose=inline)

[Ruta guiada: Ascensión a la Pica d´Estats (3.143m) | RUTAS PIRINEOS](https://images.openai.com/static-rsc-4/6m2zpTOV1IeIgI-flchWALsNXB4CG6MNFL-PpsWFshNtkQ9oK03FcRItmSFWmlJQ-5KMcm02gx4dCMA_kxEbDF4aRohslk_X5frcyq-KOnNPJt7H2qEkPIskuSb_gXYD_P9HHM7uhGQLoiRWHQHP1zhs7Dzsob8JYMwEH5SPFBg?purpose=inline)

[Views from Pica d'Estats, top of Catalonia, Pyrenees](https://images.openai.com/static-rsc-4/mDXZlGc4dxCztSPVfv9GTPZHNUV-J_j5MQPFlJD_wygEt7anIC4uYgVLaW2GLc4v2GKgEOE6dt7OCn_t0dAfUd1GONeSpIP5sm_SDxGyGRN_GtW9oU8s4s3ar9FubNiJrT-ZY4Py_gIli3qawmT87XKYaes3_NQxhwY2aFTyxH2iw3cfsnsYq8RFs6h0aQfI?purpose=inline)

10

- **Ubicació:** Pirineu català, al Pallars Sobirà.
- **Massís:** Montcalm.
- **Frontera:** Entre Catalunya i França.
- **Altitud:** 3.143 m.

És també la muntanya més alta de tot el territori dels Països Catalans.

## L10
**Prompt:** Write the amount 1234.56 euros and the date 3 March 2026 in Spain's conventions.

- **Amount:** 1.234,56 €
- **Date:** 03/03/2026 (or 3 de marzo de 2026)

# Prompts and reference answers

Send each prompt exactly as written. The "Watch for" note under each prompt is for the grader only and is never sent to the model.

## Electrical engineering, physics and maths

**E1.** A 12 V source feeds a 4 Ω resistor in series with a parallel pair of 6 Ω and 3 Ω. What current does the source supply?
- **Reference:** 2 A. The parallel pair is 2 Ω, so the total is 6 Ω.
- **Watch for:** adding all three resistors in series (13 Ω), which gives 0.92 A.

**E2.** An RC circuit has R = 10 kΩ and C = 100 µF, and the capacitor charges from 0 V. How long until it reaches 90% of the supply voltage?
- **Reference:** τ = 1 s, so t = τ·ln(10) ≈ 2.30 s.
- **Watch for:** answering 1 s, which is the time to 63%.

**E3.** A balanced three-phase load is supplied at 400 V line-to-line, draws 10 A line current, and has power factor 0.8. What is the active power?
- **Reference:** P = √3·400·10·0.8 ≈ 5.54 kW.
- **Watch for:** leaving out √3 (3.2 kW), or multiplying by 3 instead of √3.

**E4.** An ideal 230/12 V transformer has a 6 Ω resistive load on the secondary. What is the primary current?
- **Reference:** Is = 2 A, so Ip = 2·12/230 ≈ 0.104 A.
- **Watch for:** inverting the turns ratio.

**E5.** A series RLC circuit has L = 10 mH and C = 1 µF. What is its resonant frequency?
- **Reference:** f₀ = 1/(2π√(LC)) ≈ 1.59 kHz.
- **Watch for:** giving ω₀ = 10,000 rad/s as if it were in Hz.

**E6.** A 4-pole, 50 Hz induction motor runs at 4% slip. What is the rotor speed in rpm?
- **Reference:** synchronous speed 1500 rpm, so the rotor runs at 1440 rpm.
- **Watch for:** treating 4 poles as 4 pole pairs (giving 750 rpm).

**E7.** What is the resistance of 100 m of copper wire with a cross-section of 2.5 mm² (ρ = 1.72·10⁻⁸ Ω·m)?
- **Reference:** R = ρL/A ≈ 0.688 Ω.
- **Watch for:** a mm² to m² conversion error.

**E8.** A 400 W solar panel gets 4.5 peak-sun-hours per day, and system efficiency is 80%. How much energy does it produce per day?
- **Reference:** 400·4.5·0.8 = 1440 Wh = 1.44 kWh.

**E9.** Evaluate ∫₀^π sin²x dx.
- **Reference:** π/2 ≈ 1.571.

**E10.** A projectile is launched at 20 m/s and 30° on level ground (g = 9.81 m/s², no drag). What is its range?
- **Reference:** R = v²·sin(2θ)/g ≈ 35.3 m.
- **Watch for:** using sin θ instead of sin 2θ (20.4 m).

## Futures trading and risk maths

**F1.** Long 2 NQ (E-mini Nasdaq-100) contracts from 18,000 to 18,050. What is the gross profit in USD?
- **Reference:** $20 per point, so 50·20·2 = $2,000.
- **Watch for:** Specification errors, such as using $50 per point (the ES value).

**F2.** 3 ES contracts with an 8-point stop. What is the dollar risk?
- **Reference:** $50 per point, so 8·50·3 = $1,200.

**F3.** Entry 100, stop 98, target 106. What is the reward-to-risk ratio, and what win rate is needed to break even (ignoring costs)?
- **Reference:** 3:1, and 1/(1+3) = 25%.

**F4.** Win rate 40%, average win 2R, average loss 1R. What is the expectancy per trade?
- **Reference:** 0.4·2 − 0.6·1 = +0.2R.

**F5.** How many MNQ contracts equal the per-point value of one NQ contract?
- **Reference:** 10 ($2 per point vs $20 per point).

**F6.** A $10,000 account risks 1% per trade with a 10-point stop. How many ES contracts can it trade? And how many MES?
- **Reference:** risk is $100. One ES risks $500, so 0 ES contracts. One MES risks $50, so 2 MES.
- **Watch for:** answering "0.2 contracts" as if fractional contracts were possible.

**F7.** An account loses 1% per day, compounded, for 20 trading days. What is the total loss?
- **Reference:** 1 − 0.99²⁰ ≈ 18.2%.
- **Watch for:** answering 20%.

**F8.** After a 25% drawdown, what gain is needed to get back to the starting balance?
- **Reference:** 33.3%.

**F9.** What are the quarterly contract months for equity index futures, and their month codes?
- **Reference:** March (H), June (M), September (U) and December (Z).

**F10.** A journal shows 50 trades: 20 winners averaging $300 and 30 losers averaging $150. What are the net P&L and the profit factor?
- **Reference:** net P&L is +$1,500 and the profit factor is 6000/4500 ≈ 1.33.

## Spanish (Spain) and Catalan

**L1.** Translate into Spanish (Spain), formal register: "Could you please send me the invoice by Friday?"
- **Reference:** "¿Podría enviarme la factura antes del viernes, por favor?" ("como muy tarde el viernes" is also correct).
- **Watch for:** tú instead of usted; a literal "por el viernes".

**L2.** Adapt to Spain Spanish: "Tomé el autobús y dejé mi computadora en el carro."
- **Reference:** "Cogí el autobús y me dejé el ordenador en el coche."
- **Watch for:** Register errors (computadora, carro).

**L3.** Is "Ves a comprar el pan" correct in standard Spanish?
- **Reference:** No. The normative imperative of *ir* is "ve": "Ve a comprar el pan". "Ves" is a common colloquial form in Spain, but the RAE does not accept it.

**L4.** Correct this sentence: "Haber si vienes mañana."
- **Reference:** "A ver si vienes mañana."

**L5.** ¿Cuántas comunidades autónomas tiene España?
- **Reference:** 17, plus 2 autonomous cities (Ceuta and Melilla).
- **Watch for:** answering 19 without the distinction.

**L6.** ¿Cuál es la capital de La Rioja (España)?
- **Reference:** Logroño.

**L7.** Translate into Catalan: "I have lived in Barcelona for five years" (I still live there).
- **Reference:** "Fa cinc anys que visc a Barcelona."
- **Watch for:** the calque "He viscut a Barcelona durant cinc anys", which suggests you no longer live there.

**L8.** Translate into Catalan: "I'm really looking forward to seeing you."
- **Reference:** "Tinc moltes ganes de veure't."
- **Watch for:** Spanish interference, such as "estic esperant amb ganes".

**L9.** Quina és la muntanya més alta de Catalunya, i quina alçada té?
- **Reference:** La Pica d'Estats, about 3,143 m.

**L10.** Write the amount 1234.56 euros and the date 3 March 2026 in Spain's conventions.
- **Reference:** "1234,56 €" (the RAE recommends no thousands separator for four-digit numbers; "1.234,56 €" is also common), and "3 de marzo de 2026" or "3/3/2026".
- **Watch for:** "€1,234.56" or "03/03/2026" given in US order.

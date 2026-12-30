# Calcora — All-in-One Calculator

A premium, dark, navy-and-violet calculator suite built with **Python**, **OOP**, **Streamlit**, and **custom CSS**. Nine fully working tools live in one calm dashboard, and every result is kept in a private per-session history.

> **Live demo / public deployment:** not published. Nothing is hosted publicly until you explicitly approve it.

---

## Tools

| # | Tool | What it does |
|---|------|--------------|
| 01 | **Basic calculator** | Keypad + keyboard entry, parentheses, decimals, operator precedence, chained calculations after a result. |
| 02 | **Percentage calculator** | Five modes: X% of Y, X is what % of Y, percentage increase/decrease, add/subtract a %, reverse percentage. |
| 03 | **Discount calculator** | Original price, discount %, optional tax applied after discount, and a clear breakdown of savings, sale price, tax, and final price. Supports $, €, £, ₹, ¥. |
| 04 | **Age calculator** | Exact calendar years, months, and days, plus totals, next-birthday countdown, future “age at date”, and leap-day handling. |
| 05 | **Unit converter** | 10 categories (length, mass, temperature, area, volume, speed, time, digital storage, energy, pressure), temperature validation against absolute zero, swap, and “same value in other units”. |
| 06 | **Scientific calculator** | Trigonometry, inverse/hyperbolic functions, logs, roots, powers, factorial, percent, constants, degrees or radians — all through a safe parser. |
| 07 | **Currency converter** | 166 currencies with free, key-less live mid-market rates, one-hour caching, and a bundled offline snapshot fallback. |
| 08 | **Tax calculator** | Add tax to a net price or extract tax from a tax-inclusive gross total, with net/tax/gross breakdown and tax share. |
| 09 | **Calculation history** | Per-session log with stats, tool filter, text search, sorting, CSV export, delete-one, and two-step clear-all. |

Every calculation is added to history only when you explicitly press **=**, **Calculate**, **Convert**, or **Swap/Convert** — reruns never duplicate entries.

---

## Highlights

- **Premium dark dashboard** — navy background, purple/violet accents, glassy panels, custom hero, Sora headings + Inter body, bundled Material Symbols icons. The theme is configured in `.streamlit/config.toml` and polished in `ui/styles.py`.
- **Responsive** — multi-column desktop layout collapses cleanly to tablet and mobile widths (cards, keypads, result panels, and sidebar adapt).
- **Modular OOP architecture** — pure-Python calculator engines (`core/`) know nothing about Streamlit; a thin presentation layer (`ui/` + `app_pages/`) renders them.
- **Input validation & friendly errors** — every engine raises typed `CalculatorError` subclasses; errors render inline without crashing the app or polluting history.
- **No `eval()`** — expressions are parsed by a custom tokenizer and recursive-descent parser/evaluator. No `eval`, `exec`, or third-party math parser is used anywhere.
- **Free services only** — no API keys, no paid services, no accounts, no tracking. Exchange rates come from `open.er-api.com`; fonts from Google Fonts.
- **Private by design** — history lives only in `st.session_state` for the current browser session. There is no shared database and no server-side persistence. Custom home, hero, and quick links use client-side routing, so moving between tools never reloads the page or resets your history.
- **Zero placeholder pages** — every page is functional and tested.

---

## Project structure

```text
all_in_one_calculator/
├── app.py                           # Entry point: page config, navigation, sidebar footer
├── app_pages/                       # Streamlit pages (st.navigation scripts)
│   ├── home.py                      # Overview dashboard + tool launcher
│   ├── basic.py                     # 01 Basic calculator
│   ├── percentage.py                # 02 Percentage calculator
│   ├── discount.py                  # 03 Discount calculator
│   ├── age.py                       # 04 Age calculator
│   ├── units.py                     # 05 Unit converter
│   ├── scientific.py                # 06 Scientific calculator
│   ├── currency.py                  # 07 Currency converter
│   ├── tax.py                       # 08 Tax calculator
│   └── history.py                   # 09 Calculation history
├── core/                            # Pure-Python engine layer (no Streamlit imports)
│   ├── calculators/
│   │   ├── base.py                  # BaseCalculator ABC + numeric validation helpers
│   │   ├── expression.py            # Safe tokenizer + recursive-descent parser/evaluator
│   │   ├── basic.py                 # BasicCalculator / BasicResult
│   │   ├── scientific.py            # ScientificCalculator / ScientificResult
│   │   ├── percentage.py            # PercentageCalculator / PercentageResult
│   │   ├── discount.py              # DiscountCalculator / DiscountResult
│   │   ├── age.py                   # AgeCalculator / AgeResult
│   │   ├── units.py                 # UnitConverter / Unit / UnitCategory / result
│   │   ├── tax.py                   # TaxCalculator / TaxResult
│   │   └── currency.py              # CurrencyConverter / CurrencyConversionResult
│   ├── services/
│   │   ├── currency_service.py      # Live rates + offline fallback (ExchangeRates)
│   │   └── currency_catalog.py      # Names/labels for 166 ISO currency codes
│   ├── exceptions.py                # CalculatorError hierarchy
│   ├── formatting.py                # Number, percent, money, and rate formatting
│   ├── history.py                   # HistoryManager + HistoryStats
│   └── models.py                    # CalculationRecord dataclass
├── ui/                              # Streamlit presentation helpers
│   ├── state.py                     # Session defaults, history helpers, cached rate loader
│   ├── components.py                # HTML components (hero, result panel, recent list, tips…) + session-safe link handling
│   └── styles.py                    # Custom CSS
├── data/
│   └── fallback_rates.json          # Offline snapshot of USD-based rates (166 currencies)
├── assets/
│   ├── logo.svg                     # Full Calcora logo
│   └── logo-mark.svg                # Square mark / page icon
├── tests/                           # pytest suite (unit + headless Streamlit AppTest)
├── .streamlit/config.toml           # Dark navy/purple base theme + fonts
├── requirements.txt                 # Runtime dependencies
├── requirements-dev.txt             # Adds pytest
└── README.md
```

### Architecture in one paragraph

`core/` implements the calculations as small, single-purpose classes deriving from `BaseCalculator` and returning frozen dataclasses. `core/services/currency_service.py` isolates all network access behind `requests`, validates responses, and falls back to the bundled snapshot. `ui/state.py` owns all Streamlit session state (including a serializable list of history dicts), while `ui/components.py` and `ui/styles.py` own presentation. Each page in `app_pages/` wires widgets to one engine, shows friendly errors, and records successful calculations in history. Relative page paths under `app_pages/` are registered with `st.navigation` in `app.py`; `.streamlit/config.toml` provides the dark theme tokens. Custom HTML links (hero buttons, tool cards, quick links) are upgraded to Streamlit's client-side router by `install_client_side_navigation()`, so they behave like the sidebar and preserve session history instead of forcing a full reload.

---

## Getting started (local)

Requires **Python 3.11+** and **Streamlit 1.66+** (developed and tested on Python 3.14 and Streamlit 1.66.1).

```powershell
# from the all_in_one_calculator folder
python -m venv .venv
.venv\Scripts\Activate.ps1        # Windows PowerShell
# source .venv/bin/activate        # macOS / Linux

python -m pip install --upgrade pip
pip install -r requirements.txt
python -m streamlit run app.py
```

Then open the URL Streamlit prints (usually `http://localhost:8501`).

### Offline / deterministic currency mode

Currency conversion uses live rates by default. To force the bundled snapshot (for example in air-gapped demos or tests):

```powershell
$env:AIO_CALC_OFFLINE = "1"       # PowerShell
python -m streamlit run app.py
```

```bash
export AIO_CALC_OFFLINE=1         # macOS / Linux
```

Accepted truthy values: `1`, `true`, `yes`, `on` (case-insensitive). Without it, the app tries live rates first and automatically falls back to the snapshot if the network request fails, showing a clear “Reference rates in use” notice.

---

## Currency rates: source, caching, fallback

- **Primary source:** [`https://open.er-api.com/v6/latest/USD`](https://open.er-api.com/v6/latest/USD) — free, key-less, USD-based rates.
- **Supported currencies:** 166 ISO codes; each selectbox shows `CODE — Currency name`.
- **Caching:** rates are cached in-process for **1 hour** via `st.cache_data(ttl=3600)` to avoid hammering the free endpoint.
- **Validation:** responses must be `result == "success"`, contain at least 20 valid positive finite rates, and include the base currency. Anything else is treated as a failure.
- **Offline fallback:** `data/fallback_rates.json` is a snapshot bundled with the app. When the live request fails (or offline mode is on), the converter uses the snapshot and clearly labels results **REFERENCE RATES**.
- **Caveat:** these are indicative mid-market rates and do not include bank/card markups. The converter is for information, not financial advice.

---

## Privacy & data

- Calculation history is stored **only** in Streamlit `st.session_state` for the current browser session. It is never written to disk or a shared database, and it disappears when the session ends.
- Each visitor (browser session) gets an isolated history — one user's calculations are never visible to another.
- CSV export happens entirely in your browser via the download button.
- No accounts, cookies for tracking, analytics, or third-party scripts are added. The only outbound requests are the currency-rate API (when online), Google Fonts (for Inter/Sora), and Streamlit's own frontend assets.

---

## Security: why there is no `eval()`

The Basic and Scientific calculators evaluate expressions with a custom **tokenizer → recursive-descent parser → evaluator** in `core/calculators/expression.py`:

- Supports `+ − × ÷`, unary signs, parentheses, implicit multiplication, `^` (right-associative), postfix `%` and `!`, constants (`pi`, `e`, `tau`), and an allow-list of math functions.
- Rejects unknown names, attributes, strings, comprehensions, or any Python syntax. Only numbers and allow-listed math operations can be evaluated.
- Guards against abuse with limits: expression length 300 characters, 250 tokens, parenthesis depth 60, factorials only for non-negative integers up to 170, and finite-result checks.
- `tests/test_safety.py` parses every application source file and fails if `eval`/`exec` calls, star imports, or Streamlit imports inside `core/` appear.

---

## Testing

```powershell
pip install -r requirements-dev.txt
python -m pytest -q
```

The suite covers:

- **Expression parser** — precedence, associativity, functions/constants, degree/radian modes, malformed input, domain errors, injection-style input, and resource limits.
- **Calculator engines** — every mode of every tool, boundary values, and typed validation errors.
- **Unit converter** — conversions across all 10 categories, round trips, absolute-zero rules, and invalid units.
- **Currency service** — live payload parsing (mocked fetcher), fallback behavior, malformed responses, missing/corrupt snapshot, and the 166-currency bundled snapshot.
- **History** — ordering, 200-record cap, filtering, stats/tie-breaking, CSV quoting, dict round-trips, and malformed stored data tolerance.
- **Streamlit UI (AppTest, headless)** — all 10 pages render, home links, keypad/scientific flows, all single-calculation tools, validation errors, history search/filter/delete/clear, sidebar footer, and cross-session history isolation. Tests force offline currency mode for determinism.
- **Static safety checks** — no `eval`/`exec`, no star imports, no Streamlit dependency in `core/`, required files present, and no placeholder markers.

---

## Streamlit Community Cloud deployment

The app is compatible with Streamlit Community Cloud out of the box:

1. Push this folder to a GitHub repository.
2. On [share.streamlit.io](https://share.streamlit.io), create an app pointing at `app.py`.
3. `requirements.txt` is detected and installed automatically (`streamlit`, `requests`).
4. **No secrets or API keys are required.** Nothing needs to be added to the Secrets panel.
5. `.streamlit/config.toml` ships the dark theme, fonts, and toolbar settings.

> **Publishing requires explicit approval.** The project is prepared for Community Cloud, but it has not been deployed or made public. Confirm before publishing so the app is only shared intentionally.

### Deploying elsewhere (optional)

Any platform that runs a Python web process works, e.g.:

```bash
python -m streamlit run app.py --server.port $PORT --server.address 0.0.0.0 --server.headless true
```

---

## Notes & limitations

- History is session-scoped by design; it is not synced across tabs/devices and is capped at 200 records (oldest records drop off first).
- Currency rates refresh at most hourly and come from a free public endpoint; if it changes or is unreachable, the bundled snapshot keeps the converter working.
- The bundled rate snapshot is a point-in-time reference (see `data/fallback_rates.json` for its timestamp) and is not updated automatically.
- Scientific calculations use standard double-precision floating point; `tan(90°)` and similar inputs can produce very large values rather than infinity due to floating-point representation.
- The age calculator treats Feb 29 birthdays as Feb 28 in non-leap years (clamped calendar arithmetic) and supports ages up to 150 years.
- The app is desktop- and mobile-responsive, with the Streamlit sidebar collapsing to its standard mobile drawer on small screens.

---

Built with Python, Streamlit, and custom CSS. Free services only — no API keys, no accounts, no tracking.

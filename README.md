# BC Energy Governed AI Assistant

An AI assistant for BC building energy data that answers only from governed metrics, cites its sources and refuses what the data can't answer.

**Live app:** [bc-energy-governed-ai-assistant.streamlit.app](https://bc-energy-governed-ai-assistant.streamlit.app/) · **Eval:** 15 of 15 cases passed ([report](eval/reports/eval_2026-12-21_0959.md))

![An answer with a caveat about a suspect figure](docs/screenshots/04-suspect-data-caveat.jpg)

## The problem

The BC government publishes building energy and emissions data for every community in the province (the Community Energy and Emissions Inventory, or CEEI). It's public, but it's hard to use correctly without data experience:

- Some values are codes rather than numbers: `W` (withheld), `-` and blanks (not reported), and placeholder zeros.
- Some figures are suspect. One community's 2020 residential electricity is an exact copy of another place's figure.
- Electricity is in kWh and every other fuel is in GJ, so they can't be added together.
- There's no data for 2008, 2009 or 2011.
- Community, regional and provincial rows sit side by side in the same sheet.

As data grows, a formal pipeline is what keeps it usable. Each metric is defined once, so every answer, test and future dashboard uses the same number. Fixes to bad data live in a reviewable file with their reason instead of in someone's edited spreadsheet. Tests run on every rebuild, so a new CEEI release that adds a code or breaks a total gets caught before anyone sees a wrong answer. And every figure traces back to its source row, which is what makes a citation mean something.

Without that, an AI pointed at the raw file gives answers that are inconsistent at best and wrong at worst. I tested this on the raw workbook:

| Question | Ungoverned | Governed (this app) |
|---|---|---|
| BC buildings' electricity use, 2022 | 125,712 GWh | 43,281 GWh |
| Victoria's total energy use, 2022 | 825,936,900 (kWh and GJ added together) | Refused: the fuels use different units, so it offers each fuel instead |
| Port Alberni's electricity use, 2020 | 61.4 GWh | 60.6 GWh, 1 of 2 figures reported, residential figure suspect |

*Ungoverned: an AI assistant with Python, summing the raw Combined sheet. Governed: this app.*

The first answer is almost three times too high because it counts the same electricity at community, regional and provincial level. The second hides Victoria's gas use, which is nearly as large as its electricity, because each GJ is added as if it were one kWh. Neither one raises an error.

The models made mistakes even with governed data, which is why the checks below exist:

- Gemini 3.5 Flash-Lite (Google's model, on its free tier) copied 2,773,039 GJ as 2,773,309. It looked right and carried a source line.
- gpt-oss-120b (OpenAI's open-weight model, run on Groq) gave Port Alberni's 2020 figure without saying that only 1 of 2 figures was reported or that the other was suspect.
- gpt-oss-120b corrected "Vancover" to Vancouver before calling the tool, so no code check could catch it.
- Gemini 3.5 Flash-Lite refused an average per connection as if it were one household's figure.

I built this with Claude as a tutor and coding assistant, and it made mistakes too. It told me fixes were live while the app was still running old code (Streamlit doesn't reload imported modules), and an early tool label said Surrey had "no 2015 data" for propane, when Surrey simply has no piped propane.

## How it works

```mermaid
flowchart LR
    A[CEEI Excel] --> B[DuckDB] --> C[dbt models and tests] --> D[MetricFlow metrics] --> E[Agent tools] --> F[Gemini] --> G[Streamlit app]
```

1. **Ingest:** Python loads the CEEI workbook's Combined sheet into DuckDB.
2. **dbt staging:** one row per place, source, sub-sector and year. Placeholder codes become NULL, with their meaning in a status column.
3. **dbt intermediate:** a `suspect_values` seed marks suspect and caveated figures with a reason, and unallocated lines are derived.
4. **dbt marts:** `fct_energy` and `dim_org_unit`, with generic and custom tests on every layer.
5. **MetricFlow:** four governed metrics: consumption, emissions, coverage, and consumption per connection.
6. **Agent tools:** `get_metric` and `compare_years`. The model can't run SQL. Change between years is calculated in tested Python, and the tools refuse to mix energy types.
7. **Model:** Gemini 3.5 Flash-Lite on the free tier, through one `ask_model()` function so the provider can be swapped by configuration. An 11-rule system prompt sets out what to answer, cite and refuse. The last three turns are sent as text so follow-ups such as "what about 2015?" work, but every figure is looked up again.
8. **Figure check:** every number in an answer must appear in a tool result. If one doesn't, the agent retries once, then refuses rather than show it.
9. **App:** Streamlit, with a "How this was answered" panel showing every tool call, its arguments and its result.

| | |
|---|---|
| ![Change between years](docs/screenshots/02-change-between-years.jpg) | ![How this was answered](docs/screenshots/03-how-this-was-answered.jpg) |
| ![Fuels kept separate](docs/screenshots/05-fuels-kept-separate.jpg) | ![Forecast refused](docs/screenshots/06-forecast-refused.jpg) |

## How I know it works

An eval runs 15 hand-written questions through the full agent and scores each one automatically. The latest run passed all 15:

- **Answers (8/8):** the right tool and arguments, the value within tolerance, a source line, and the caveats the case requires.
- **Refusals (5/5):** a forecast, per capita, a household, a total across fuels and a place outside BC. No figures looked up, and the answer reads as a refusal.
- **Clarifications (2/2):** a year with no data ("since 2009") and a misspelled place. The assistant asks instead of guessing, and the "since 2009" answer must also list the years that do have data.
- **Every case:** each figure in the answer must match a tool result exactly. No retries were needed.

This is one run of one model on 15 cases. More cases will be added as the project grows, starting with repeat tests for the failures above, emissions questions and questions about several fuels.

## Key decisions

| Decision | Why | Trade-off |
|---|---|---|
| Placeholder codes become NULL, with their meaning in a status column | A `W` or placeholder 0 can't slip into a sum or average, and the assistant can say *why* a figure is missing | Every metric has to report coverage, or totals look complete when they aren't |
| Energy types are never added together, enforced in the tool code | kWh and GJ can't be added. A rule in code can't be talked around the way a prompt can | "Total energy" questions are refused, even though people ask them |
| No gpt-oss-120b fallback (on Groq) when Gemini hits its limit | The same eval showed gpt-oss-120b breaking three project rules. A refusal is still governed; a less-governed answer isn't | When the free limit is reached, users see a "try again later" message |

<details>
<summary>Other decisions</summary>

- **Totals built bottom-up:** regional and provincial figures are summed from community rows. CEEI's published regional totals are kept only for reconciliation, because they leave out some consumption.
- **A seed file for data exceptions:** every suspect or caveated figure is one row in `suspect_values.csv` with its reason, so adding one doesn't change SQL.
- **Change over time in Python, not MetricFlow:** a MetricFlow offset metric broke around the missing years. The tool computes any pair of years and says plainly when one is missing.
- **A coverage metric:** totals report their gaps ("1 of 2 figures reported"), counting withheld, unreported and suspect figures as missing.
- **The built warehouse is committed:** the app reads a prebuilt `warehouse.duckdb`, which takes the riskiest step out of deploying. Raw files stay out of the repo.

</details>

## What I learned

- **Code guardrails have limits.** I moved every rule I could into tool code. But gpt-oss-120b corrected "Vancover" before the tool ever saw it, so the close-names check never ran. Some rules can only live in the prompt, and only an eval tells you whether a model follows them.
- **An eval turns opinions into decisions.** gpt-oss-120b on Groq looked like an easy fallback. Changing one setting and rerunning the same cases showed it would quietly serve less-governed answers.
- **Most of the work was data, not AI.** Placeholder codes, duplicate rows, suspect values and reconciling regional totals took far longer than the agent. That work is also what makes the answers trustworthy.
- **What I'd do differently:** write the eval cases before the agent, not after. They'd have defined "done" for every prompt change.

## Next steps

- A map of communities, using municipal and regional district boundaries from the BC Data Catalogue
- Per-capita figures, using BC Stats population estimates
- Heating degree days from Environment and Climate Change Canada, to separate "used less energy" from "had a warmer winter"
- Census dwelling and heating-fuel data from Statistics Canada, to explain differences between places
- More eval cases, and the same eval on a second model
- The estimated fuels (wood, heating oil and delivered propane), which are left out for now
- Updates based on CEEI's answers to my questions about the data

## Run it locally

Windows PowerShell, from the project root:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
copy .env.example .env        # then add a free Gemini API key from Google AI Studio
streamlit run app/app.py      # the app
python -m eval.run_eval       # the eval (about 40 free-tier requests)
```

The built warehouse (`data/warehouse.duckdb`) is included, so the app runs without rebuilding. To rebuild it from the source workbook, put the CEEI file in `data/raw/`, run `python scripts/load_combined.py`, then `dbt build` from `ceei_dbt/`.

## Data source

[CEEI Buildings Data 2007-2022](https://www2.gov.bc.ca/gov/content/environment/climate-change/data/ceei/current-data), "B.C. utilities energy data at the community level", Province of British Columbia. <!-- TODO: the dataset page doesn't state a licence; confirm the terms of use with CEEI -->

Code licensed under MIT (see [LICENSE](LICENSE)).

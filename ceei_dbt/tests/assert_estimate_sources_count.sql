-- is_estimate is derived from the 'Estimate-' name prefix (DECISIONS.md 2026-12-05).
-- Exactly three sources are estimates: Heating Oil, Propane, Wood. A new or renamed
-- source changes the count and fails here instead of silently landing on either side.
select count(distinct source_name) as estimate_sources
from {{ ref('fct_energy') }}
where is_estimate
having count(distinct source_name) <> 3

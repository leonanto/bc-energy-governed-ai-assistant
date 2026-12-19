-- One row per org unit, source, energy type, sub-sector and year
-- All rows are kept, including withheld, not_reported, not_applicable and suspect,
-- so the agent can explain a missing value. Metrics filter on value_status.
-- Never sum consumption across energy types: energy_unit differs, and one source can
-- report two fuels (NG and PPRO, 2026-11-24).
-- Org unit attributes (name, part, level, parent) live in dim_org_unit.

with int_values as (

    select * from {{ ref('int_ceei_values') }}

),

final as (

    select
        -- grain
        org_unit,
        source_name,
        energy_type,
        sub_sector,
        year,
        make_date(year, 1, 1) as year_start,  -- MetricFlow time dimensions must be dates

        -- measure context
        energy_unit,

        -- source attribute (no dim_source, DECISIONS.md 2026-12-05)
        coalesce(source_name like 'Estimate-%', false) as is_estimate,

        -- measures
        consumption,
        emissions,
        connections,

        -- status and lineage
        value_status,
        connections_status,
        flag_reason,
        flag_reason_plain,
        provenance

    from int_values
    -- community grain only (DECISIONS.md 2026-11-17, option C): published regional and
    -- provincial rows stay in int_ceei_values for reconciliation, so sums never double count
    where level not in ('region', 'province')

)

select * from final

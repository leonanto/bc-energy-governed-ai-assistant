-- One row per org unit code, including derived codes (DECISIONS.md 2026-12-04).
-- Name: the most frequent org_name on reported rows; ties go to the latest year, then
-- alphabetical order. The three unallocated codes (300 + region digits) have no
-- reported rows, so they take the parent region's name plus "(unallocated)".
-- org_name stays as the source writes it; display labels are set by the agent.

with int_values as (

    select * from {{ ref('int_ceei_values') }}

),

name_counts as (

    select
        org_unit,
        org_name,
        count(*)  as n,
        max(year) as last_year
    from int_values
    where provenance = 'reported'
    group by org_unit, org_name

),

canonical_names as (

    select org_unit, org_name
    from name_counts
    qualify row_number() over (
        partition by org_unit
        order by n desc, last_year desc, org_name
    ) = 1

),

org_units as (

    -- level and parent_org_unit are consistent per code, so distinct gives one row each
    select distinct
        org_unit,
        level,
        parent_org_unit
    from int_values

),

final as (

    select
        o.org_unit,
        case
            when o.level = 'unallocated' then parent.org_name || ' (unallocated)'
            else own.org_name
        end as org_name,
        o.level,
        o.parent_org_unit
    from org_units o
    left join canonical_names own    on own.org_unit    = o.org_unit
    left join canonical_names parent on parent.org_unit = o.parent_org_unit

)

select * from final

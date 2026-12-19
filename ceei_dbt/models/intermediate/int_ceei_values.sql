with staging as (

    select * from {{ ref('stg_ceei') }}

),

scoped as (

    select
        *,
        -- rows the 2026-11-19 window rule applies to
        coalesce(source_name = 'Fortis Electric'
         and (value_status = 'not_reported'
              or (consumption = 0 and connections = 0)), false) as in_fortis_window,
        -- largest consumption for this series across all years
        max(consumption) over (
            partition by org_unit, source_name, energy_type, sub_sector
        ) as max_consumption_any_year
    from staging

),

fortis_window as (

    select * exclude (max_consumption_any_year) replace (
        case
            when in_fortis_window and max_consumption_any_year > 0 then 'not_reported'
            when in_fortis_window then 'not_applicable'
            else value_status
        end as value_status,
        case
            when in_fortis_window and max_consumption_any_year > 0 then 'not_reported'
            when in_fortis_window then 'not_applicable'
            else connections_status
        end as connections_status,        
        case when in_fortis_window then null else consumption end as consumption,
        case when in_fortis_window then null else emissions   end as emissions,
        case when in_fortis_window then null else connections end as connections
    )
    from scoped

),

flagged as (

    select
        v.* replace (
            case when s.status = 'suspect' then 'suspect' else v.value_status end as value_status,
            case when s.status = 'suspect' then null else v.consumption end as consumption,
            case when s.status = 'suspect' then null else v.emissions   end as emissions
        ),
        -- seed reason for both statuses; value_status says which kind (DECISIONS.md 2026-12-04)
        s.reason as flag_reason,
        s.reason_plain as flag_reason_plain
    from fortis_window v
    left join {{ ref('suspect_values') }} s
      on  s.source_name = v.source_name
      and s.sub_sector  = v.sub_sector
      and s.year        = v.year
      and (s.org_unit is null or s.org_unit = v.org_unit)

),

derived_lines as (

    -- regional-only values copied down so bottom-up totals keep them
    select
        * replace (
            case when org_unit = '1005957' then '2005957'
                 else '300' || right(org_unit, 4) end           as org_unit,
            case when org_unit = '1005957' then 'unincorporated'
                 else 'unallocated' end                         as level,
            org_unit                                            as parent_org_unit
        ),
        case when org_unit = '1005957' then 'allocated_from_region'
             else 'unallocated' end                             as provenance
    from flagged
    where level = 'region'
      and (
            (org_unit = '1005957' and source_name = 'Yukon Electric (Atco)')                         -- Stikine
         or (org_unit = '1005927' and source_name = 'Fortis Gas'    and sub_sector = 'CSMI'
                                   and year between 2012 and 2016)                                   -- Powell River
         or (org_unit = '1005905' and source_name = 'Big White Gas' and sub_sector = 'CSMI'
                                   and year = 2021)                                                  -- Big White
         or (org_unit = '1005923' and source_name = 'BC Hydro'      and sub_sector = 'Res'
                                   and year = 2020)                                                  -- Alberni-Clayoquot
      )

),

final as (

    select *, 'reported' as provenance from flagged
    union all by name
    select * from derived_lines

)

select * from final

with source as (
    select * from {{ source('ceei', 'combined') }}
),

deduped as (
    select *
    from source
    qualify row_number() over (
        partition by
            year, ORG_UNIT, "SOURCE", "Data Source ID", ORG_PART, ORG_NAME,
            ENERGY_TYPE, ENERGY_UNIT, SUB_SECTOR, CONSUMPTION_TOTAL,
            CONNECTION_TOTAL, "EMISSIONS NET IMPORTS (TCO2e)", "Look up"
        order by source_row
    ) = 1
),

-- 7: trim every text column, blanks to NULL, snake_case names
cleaned as (
    select
        source_row,
        nullif(trim(year), '')                            as year,
        nullif(trim("Data Source ID"), '')                as data_source_id,
        nullif(trim(ORG_UNIT), '')                        as org_unit,
        nullif(trim(ORG_PART), '')                        as org_part,
        nullif(trim(ORG_NAME), '')                        as org_name,
        nullif(trim("SOURCE"), '')                        as source_name,
        nullif(trim(SUB_SECTOR), '')                      as sub_sector,
        nullif(trim(ENERGY_TYPE), '')                     as energy_type,
        nullif(trim(ENERGY_UNIT), '')                     as energy_unit,
        nullif(trim(CONSUMPTION_TOTAL), '')               as consumption_raw,
        nullif(trim(CONNECTION_TOTAL), '')                as connections_raw,
        nullif(trim("EMISSIONS NET IMPORTS (TCO2e)"), '') as emissions_raw
    from deduped
),

recoded as (
    select * replace (
        case when org_unit = '5951032' and org_name = 'Bulkley-Nechako'
             then '1005951' else org_unit end as org_unit
    )
    from cleaned
),

-- 9: level, parent and raw status
classified as (
    select
        *,
        case
            when org_unit = '9000000' then 'province'
            when org_unit like '100%' then 'region'
            when org_unit like '200%' then 'unincorporated'
            when org_unit like '59%'  then 'municipality'
        end as level,                                    
        case
            when org_unit like '100%' then '9000000'
            when org_unit like '200%' then '100' || right(org_unit, 4)
            when org_unit like '59%'  then '100' || left(org_unit, 4)
        end as parent_org_unit,                           

        -- one status per row for consumption and emissions
        case
            when consumption_raw = 'W' then 'withheld'
            when consumption_raw = '-' then 'not_reported'          -- Fortis Electric
            when consumption_raw is null then 'not_reported'        -- Fortis Gas blank
            when try_cast(consumption_raw as double) is not null then 'reported'
        end as value_status,                               

        -- connections follow their own rules
        case
            when source_name like 'Estimate-%' then 'not_applicable'  -- placeholder 1
            when connections_raw = '-' or connections_raw is null then 'not_reported'
            when try_cast(connections_raw as double) is not null then 'reported'
        end as connections_status
    from recoded
),

-- 10: typed values; placeholders become NULL via the status
final as (
    select
        source_row,
        try_cast(year as integer)                          as year,
        org_unit,
        org_name,
        org_part,
        level,
        parent_org_unit,
        data_source_id,
        source_name,
        energy_type,
        energy_unit,
        sub_sector,
        value_status,
        connections_status,
        consumption_raw,
        connections_raw,
        emissions_raw,
        case when value_status = 'reported'
             then try_cast(consumption_raw as double) end  as consumption,
        case when value_status = 'reported'
             then try_cast(emissions_raw as double) end    as emissions,   -- drops the 61 Fortis 0s
        case when connections_status = 'reported'
             then try_cast(connections_raw as double) end  as connections  -- drops estimate 1s
    from classified
)

select * from final
{{ config(severity='warn') }}

with raw_rows as (
    select count(*) as raw_count
    from {{ source('ceei', 'combined') }}
),

staged_rows as (
    select count(*) as stage_count
    from {{ ref('stg_ceei') }}
)

select
    r.raw_count,
    s.stage_count,
    r.raw_count - s.stage_count as removed
from raw_rows as r
cross join staged_rows as s
where r.raw_count - s.stage_count <> 2
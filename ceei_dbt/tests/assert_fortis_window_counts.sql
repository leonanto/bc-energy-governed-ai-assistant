-- The Fortis Electric window rule (DECISIONS.md 2026-11-19) gives 53 not_reported
-- and 26 not_applicable rows. Returns a row for each status whose count differs.

with actual as (

    select value_status, count(*) as actual_n
    from {{ ref('int_ceei_values') }}
    where in_fortis_window
      and provenance = 'reported'
    group by value_status

),

expected as (

    select * from (values
        ('not_reported', 53),
        ('not_applicable', 26)
    ) as t(value_status, expected_n)

)

select
    coalesce(a.value_status, e.value_status) as value_status,
    a.actual_n,
    e.expected_n
from actual as a
full outer join expected as e
    on a.value_status = e.value_status
where a.actual_n is distinct from e.expected_n

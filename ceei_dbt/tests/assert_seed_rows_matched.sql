-- Every suspect_values row must match at least one source row in int_ceei_values.
-- A row that matches nothing (a typo in a label, a wrong code or year) would
-- silently flag nothing. Returns the unmatched seed rows.

select s.*
from {{ ref('suspect_values') }} as s
where not exists (
    select 1
    from {{ ref('int_ceei_values') }} as v
    where v.provenance = 'reported'
      and v.source_name = s.source_name
      and v.sub_sector  = s.sub_sector
      and v.year        = s.year
      and (s.org_unit is null or s.org_unit = v.org_unit)
)

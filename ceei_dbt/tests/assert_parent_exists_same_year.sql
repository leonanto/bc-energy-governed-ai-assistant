select c.*
from {{ ref('stg_ceei') }} as c 
left join (Select distinct org_unit, year from {{ ref('stg_ceei') }}) as p
on p.org_unit = c.parent_org_unit
and p.year = c.year
where p.org_unit is null
and c.level <> 'province'
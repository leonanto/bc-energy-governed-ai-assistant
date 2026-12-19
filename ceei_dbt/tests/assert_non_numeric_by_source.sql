select source_row, source_name, consumption_raw
from {{ ref('stg_ceei') }}
where consumption is null
  and not (
        (coalesce(consumption_raw, '') = 'W' and source_name like 'Estimate-%')
     or (coalesce(consumption_raw, '') = '-' and source_name = 'Fortis Electric')
     or (consumption_raw is NULL and source_name = 'Fortis Gas')
  )

  
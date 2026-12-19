-- Daily time spine MetricFlow requires (one row per day). CEEI data is yearly, 2007-2022;
-- the spine runs to 2030 so a new CEEI release doesn't need a change here.
select cast(range as date) as date_day
from range(date '2007-01-01', date '2031-01-01', interval 1 day)

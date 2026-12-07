select name,
CASE
when age < 18 then 'minor'
when age<=64 then 'adult'
else 'senior'
end as age_group
from users

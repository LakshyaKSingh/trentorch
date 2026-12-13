select name,region,age,rank() over (partition by region order by age DESC) as age_rank from users

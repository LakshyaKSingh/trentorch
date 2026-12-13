with recursive reports(id,name,depth) as (
  select id,name,1 from employees where manager_id=1
  union ALL
  select e.id,e.name,r.depth+1
  from employees e
  join reports r on r.id = e.manager_id
)

select id,name,depth from reports

with dept_avg as 
(
SELECT department, avg(salary) as avg_salary
from employees
group by department
)

SELECT e.name, e.department, e.salary
from employees e
join dept_avg d on d.department = e.department
where e.salary > d.avg_salary

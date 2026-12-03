select e.name as employee, m.name as manager from employees e join employees m on e.manager_id = m.id

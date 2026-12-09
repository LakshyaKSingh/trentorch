select id,name,age from users where age>(select avg(age) from users)

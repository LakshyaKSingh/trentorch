select o.user_id,o.product,u.name from orders o inner join users u on o.user_id = u.id;

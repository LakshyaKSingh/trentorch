select o.id as order_id, u.name from users u  right join orders o on o.user_id=u.id
